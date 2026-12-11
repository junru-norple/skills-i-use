#!/usr/bin/env python3
"""Task-local, restartable source inventory and literal-search index (Python 3.10+).

No network, model calls, automatic OCR, archive extraction, or source writes.
Indexing is NOT reading/verification. See references/large-corpus.md.
"""
import argparse
import contextlib
import fnmatch
import hashlib
import json
import os
from pathlib import Path
import sqlite3
import stat
import sys
import time
import uuid
import zipfile
import xml.etree.ElementTree as ET

SCHEMA = "poster-corpus/1"
TEXT = {".txt", ".md", ".rst", ".tex", ".log", ".jsonl", ".json", ".yaml", ".yml"}
SKIP_DIRS = {".git", "node_modules", ".venv", "__pycache__"}
CHARS = 6000


def emit(obj):
    print(json.dumps(obj, ensure_ascii=False, indent=2))


def signature(path):
    s = path.stat()
    return [s.st_size, s.st_mtime_ns, s.st_ctime_ns]


def linked_path(path):
    attrs = getattr(path.lstat(), 'st_file_attributes', 0)
    return path.is_symlink() or bool(attrs & getattr(stat, 'FILE_ATTRIBUTE_REPARSE_POINT', 0x400))


def digest(path, deadline=None):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            if deadline and time.monotonic() > deadline:
                raise TimeoutError("Batch time budget reached while hashing; retry this file.")
            h.update(block)
    return h.hexdigest()


def meta(db, key, value=None):
    if value is not None:
        db.execute("INSERT OR REPLACE INTO meta VALUES (?,?)", (key, json.dumps(value, ensure_ascii=False)))
    row = db.execute("SELECT value FROM meta WHERE key=?", (key,)).fetchone()
    return json.loads(row[0]) if row else None


def connect(workspace):
    p = workspace.resolve() / "corpus.sqlite"
    if not p.is_file():
        raise ValueError("Initialize this task workspace first.")
    db = sqlite3.connect(p, timeout=5)
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys=ON")
    db.execute("PRAGMA cache_size=-8192")
    db.execute("PRAGMA temp_store=FILE")
    if meta(db, "schema") != SCHEMA:
        db.close()
        raise ValueError("Unsupported corpus schema; do not overwrite this workspace.")
    return db


@contextlib.contextmanager
def writer(workspace):
    """OS-held lock, released even if the process is killed. Keep the inode."""
    p = workspace.resolve() / "writer.lock"
    with p.open("a+b") as f:
        if f.tell() == 0:
            f.write(b"0")
            f.flush()
        f.seek(0)
        try:
            if os.name == "nt":
                import msvcrt
                msvcrt.locking(f.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl
                fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError as exc:
            raise ValueError("Another writer is using this task workspace.") from exc
        try:
            yield
        finally:
            if os.name == "nt":
                f.seek(0)
                msvcrt.locking(f.fileno(), msvcrt.LK_UNLCK, 1)
            else:
                fcntl.flock(f, fcntl.LOCK_UN)


def init(args):
    w = args.workspace.resolve()
    roots = [str(Path(p).resolve(strict=True)) for p in args.root]
    for i, raw in enumerate(roots):
        p = Path(raw)
        if not p.is_dir() or p == w or p in w.parents or w in p.parents:
            raise ValueError("Source roots must be directories separate from the workspace.")
        if any(p == Path(q) or p in Path(q).parents or Path(q) in p.parents for q in roots[:i]):
            raise ValueError("Source roots must not overlap.")
    w.mkdir(parents=True, exist_ok=True)
    with writer(w):
        if (w / "corpus.sqlite").exists():
            with contextlib.closing(connect(w)) as db:
                if meta(db, "task_id") != args.task_id or meta(db, "roots") != roots or meta(db, "exclude") != args.exclude:
                    raise ValueError("Existing task/roots/excludes differ; use a new workspace.")
                return {"task_id": args.task_id, "reused": True}
        db = sqlite3.connect(w / "corpus.sqlite")
        with contextlib.closing(db):
            db.executescript("""
            CREATE TABLE meta(key TEXT PRIMARY KEY,value TEXT NOT NULL);
            CREATE TABLE files(id INTEGER PRIMARY KEY,root TEXT,rel TEXT,path TEXT UNIQUE,
              size INTEGER,mtime INTEGER,ctime INTEGER,seen TEXT,status TEXT,
              sha256 TEXT,parser TEXT,note TEXT);
            CREATE INDEX file_status ON files(status,id);
            CREATE TABLE chunks(id INTEGER PRIMARY KEY AUTOINCREMENT,file_id INTEGER REFERENCES files(id),
              sha256 TEXT,locator TEXT,text TEXT);
            CREATE INDEX chunk_file ON chunks(file_id);
            CREATE TABLE reviews(chunk_id INTEGER PRIMARY KEY REFERENCES chunks(id) ON DELETE CASCADE,
              note TEXT NOT NULL,reviewed_at TEXT);
            CREATE TABLE scan_errors(path TEXT,error TEXT);
            """)
            search_mode = "literal_scan"
            try:
                db.executescript("""
                CREATE VIRTUAL TABLE search USING fts5(text,content='chunks',content_rowid='id',tokenize='trigram');
                CREATE TRIGGER chunks_ai AFTER INSERT ON chunks BEGIN
                  INSERT INTO search(rowid,text) VALUES(new.id,new.text); END;
                CREATE TRIGGER chunks_ad AFTER DELETE ON chunks BEGIN
                  INSERT INTO search(search,rowid,text) VALUES('delete',old.id,old.text); END;
                """)
                search_mode = "fts5_trigram"
            except sqlite3.OperationalError:
                pass
            for k, v in {"schema": SCHEMA, "task_id": args.task_id, "roots": roots,
                         "exclude": args.exclude, "search_mode": search_mode,
                         "scan_state": "not_started"}.items():
                meta(db, k, v)
            db.commit()
    return {"task_id": args.task_id, "search_mode": search_mode, "workspace": str(w)}


def scan(db):
    generation = uuid.uuid4().hex
    meta(db, "scan_state", "scanning")
    db.execute("DELETE FROM scan_errors")
    db.commit()
    excluded = links = seen = errors = 0
    patterns = meta(db, "exclude")

    def problem(path, exc):
        nonlocal errors
        errors += 1
        db.execute("INSERT INTO scan_errors VALUES (?,?)", (str(path), str(exc)[:1000]))

    def walk(directory, root):
        nonlocal excluded, links
        try:
            with os.scandir(directory) as entries:
                for entry in entries:
                    try:
                        p = Path(entry.path)
                        if linked_path(p):
                            links += 1
                            continue
                        rel = p.relative_to(root).as_posix()
                        if any(fnmatch.fnmatchcase(rel, pattern) for pattern in patterns):
                            excluded += 1
                            continue
                        if entry.is_dir(follow_symlinks=False):
                            if entry.name in SKIP_DIRS:
                                excluded += 1
                            else:
                                yield from walk(p, root)
                        elif entry.is_file(follow_symlinks=False):
                            yield p, rel
                    except OSError as exc:
                        problem(entry.path, exc)
        except OSError as exc:
            problem(directory, exc)

    try:
        for raw in meta(db, "roots"):
            root = Path(raw)
            for path, rel in walk(root, root):
                try:
                    size, mtime, ctime = signature(path)
                    db.execute("""INSERT INTO files(root,rel,path,size,mtime,ctime,seen,status,note)
                    VALUES (?,?,?,?,?,?,?,'pending','') ON CONFLICT(path) DO UPDATE SET
                    size=excluded.size,mtime=excluded.mtime,ctime=excluded.ctime,seen=excluded.seen,
                    status=CASE WHEN files.size!=excluded.size OR files.mtime!=excluded.mtime
                    OR files.ctime!=excluded.ctime OR files.status='missing' THEN 'pending' ELSE files.status END,
                    note=CASE WHEN files.size!=excluded.size OR files.mtime!=excluded.mtime
                    OR files.ctime!=excluded.ctime THEN 'Source changed; old evidence requires recheck.' ELSE files.note END
                    """, (raw, rel, str(path), size, mtime, ctime, generation))
                    seen += 1
                    if seen % 100 == 0:
                        db.commit()
                except OSError as exc:
                    problem(path, exc)
        if not errors:
            db.execute("UPDATE files SET status='missing' WHERE seen!=?", (generation,))
        # After any incomplete scan, unvisited sources are NOT confirmed absent/current.
        meta(db, "scan_state", "complete" if not errors else "incomplete")
        meta(db, "scan_generation", generation)
        meta(db, "scan_counts", {"seen_files": seen, "excluded_entries": excluded,
                                  "skipped_links": links, "errors": errors})
        db.commit()
    except BaseException:
        db.commit()  # Preserve discovered metadata; restart scan to reconcile missing files.
        raise
    return status(db)


def source_path(row):
    p = Path(row["path"])
    root = Path(row["root"])
    if linked_path(p) or not p.is_file() or root not in p.resolve().parents:
        raise ValueError("Source disappeared or resolves outside the authorized root.")
    # Reject symlink/junction components as well as symlink leaves.
    for part in (p, *p.parents):
        if part == root:
            break
        if linked_path(part):
            raise ValueError("Symlink/junction sources require an explicit separate source root.")
    return p


def bounded_text(path):
    # Bounded readline also handles multi-gigabyte one-line logs without loading a line.
    with path.open("r", encoding="utf-8-sig", errors="strict", newline="") as f:
        line, column, buffer = 1, 1, ""
        start_line, start_column = 1, 1
        while True:
            text = f.readline(CHARS - len(buffer))
            if not text:
                break
            if "\x00" in text:
                raise ValueError("NUL bytes: not supported UTF-8 text; select an explicit converter.")
            buffer += text
            end_line, end_column = line, column + len(text) - 1
            if text.endswith("\n"):
                line, column = line + 1, 1
            else:
                column += len(text)
            if len(buffer) >= CHARS:
                yield f"lines:{start_line}:{start_column}-{end_line}:{end_column}", buffer
                buffer = ""
                start_line, start_column = line, column
        if buffer:
            yield f"lines:{start_line}:{start_column}-{end_line}:{end_column}", buffer


def xml_member(z, name):
    info = z.getinfo(name)
    if info.file_size > 32 * 1024 * 1024:
        raise ValueError("Office XML member exceeds 32 MiB; use a bounded external parser.")
    raw = z.read(info)
    if b"<!DOCTYPE" in raw or b"<!ENTITY" in raw:
        raise ValueError("XML entities are not allowed.")
    return ET.fromstring(raw)


def extract(path, info):
    suffix = path.suffix.lower()
    if suffix in TEXT:
        info.update(parser="utf8-lines/1", scope="text_only")
        yield from bounded_text(path)
    elif suffix == ".pdf":
        try:
            import fitz
        except ImportError as exc:
            raise NotImplementedError("PDF needs PyMuPDF or an external mapped extraction.") from exc
        info.update(parser="pymupdf-text/1", scope="text_only; figures/tables/reading order require visual review")
        with fitz.open(path) as doc:
            if doc.needs_pass:
                raise ValueError("Encrypted PDF; authorized unlocked source required.")
            if len(doc) > 5000:
                raise NotImplementedError("PDF exceeds 5000 pages; split into mapped page batches.")
            empty = 0
            for i, page in enumerate(doc):
                text = page.get_text(sort=True)
                if not text.strip():
                    empty += 1
                for start in range(0, len(text), CHARS):
                    yield f"pdf_page:{i + 1};text_chars:{start + 1}-{min(start + CHARS,len(text))}", text[start:start + CHARS]
            if empty:
                info.update(partial=True, note=f"{empty} pages have no extracted text; inspect/OCR, not automatically blank.")
    elif suffix == ".docx":
        info.update(parser="docx-main-xml/1", scope="main_body_text_only", partial=True,
                    note="Headers, footnotes, images and layout not extracted; main-body paragraph ordinals are not page numbers.")
        with zipfile.ZipFile(path) as z:
            root = xml_member(z, "word/document.xml")
            ns = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
            for i, paragraph in enumerate(root.iter(ns + "p"), 1):
                text = "".join(n.text or "" for n in paragraph.iter(ns + "t"))
                for start in range(0, len(text), CHARS):
                    yield f"docx_main_paragraph:{i};chars:{start + 1}", text[start:start + CHARS]
    elif suffix == ".pptx":
        try:
            from pptx import Presentation
        except ImportError as exc:
            raise NotImplementedError("PPTX requires python-pptx or an external mapped extraction.") from exc
        info.update(parser="python-pptx-text/1", scope="slide_text_only", partial=True,
                    note="Charts, images, notes and layout require separate inspection.")
        prs = Presentation(str(path))
        for i, slide in enumerate(prs.slides, 1):
            for j, shape in enumerate(slide.shapes, 1):
                text = shape.text if shape.has_text_frame else ""
                if shape.has_table:
                    text += "\n" + "\n".join("\t".join(c.text for c in row.cells) for row in shape.table.rows)
                for start in range(0, len(text), CHARS):
                    yield f"slide:{i};shape:{j};chars:{start + 1}", text[start:start + CHARS]
    else:
        raise NotImplementedError("Route tables to analysis; scans/images to OCR+visual review; audio/video to timed transcription; other formats to a mapped adapter.")


def save_chunks(db, row, sha, segments, args, deadline):
    db.execute("DELETE FROM chunks WHERE file_id=?", (row["id"],))
    count = 0
    pending = []
    for locator, text in segments:
        if time.monotonic() > deadline:
            raise TimeoutError("Batch time budget reached; this file will restart, completed files remain saved.")
        if not isinstance(locator, str) or not locator.strip() or not isinstance(text, str):
            raise ValueError("Each extraction segment requires nonempty locator and text string.")
        if len(text) > CHARS:
            raise ValueError(f"Segment exceeds {CHARS} characters; split while preserving its locator.")
        if not text.strip():
            continue
        count += 1
        if count > args.max_chunks:
            raise NotImplementedError("File exceeds chunk budget; split or summarize through a mapped adapter.")
        pending.append((row["id"], sha, locator, text))
        if len(pending) >= 200:
            db.executemany("INSERT INTO chunks(file_id,sha256,locator,text) VALUES (?,?,?,?)", pending)
            pending.clear()
    if pending:
        db.executemany("INSERT INTO chunks(file_id,sha256,locator,text) VALUES (?,?,?,?)", pending)
    return count


def ingest(db, args):
    if meta(db, "scan_state") != "complete":
        raise ValueError("Finish a successful inventory scan before ingestion.")
    db.execute("UPDATE files SET status='pending',note='Recovered interrupted file; restarting.' WHERE status='working'")
    selected = args.file_id or []
    selection = " AND id IN (" + ",".join("?" for _ in selected) + ")" if selected else ""
    if args.retry:
        db.execute("UPDATE files SET status='pending' WHERE status IN ('error','deferred','needs_adapter')" + selection, selected)
    db.commit()
    started = time.monotonic()
    deadline = started + args.seconds
    attempted = total_bytes = 0
    last_id = 0
    while attempted < args.max_files and time.monotonic() < deadline:
        row = db.execute("SELECT * FROM files WHERE status='pending' AND id>?" + selection + " ORDER BY id LIMIT 1", (last_id, *selected)).fetchone()
        if not row:
            break
        last_id = row["id"]
        attempted += 1
        if row["size"] > min(args.max_file_bytes, args.max_bytes):
            db.execute("UPDATE files SET status='deferred',note='Above file byte budget; choose an adapter or raise the measured limit.' WHERE id=?", (row["id"],))
            db.commit()
            continue
        if total_bytes + row["size"] > args.max_bytes:
            break
        total_bytes += row["size"]
        db.execute("UPDATE files SET status='working' WHERE id=?", (row["id"],))
        db.commit()
        try:
            p = source_path(row)
            before = signature(p)
            if before != [row["size"], row["mtime"], row["ctime"]]:
                raise ValueError("Source changed since inventory; rescan before ingestion.")
            info = {"partial": False, "note": ""}
            sha = digest(p, deadline)
            count = save_chunks(db, row, sha, extract(p, info), args, deadline)
            if signature(p) != before:
                raise ValueError("Source changed during extraction; discard this attempt and rescan.")
            state = "partial" if info["partial"] or count == 0 else "indexed"
            db.execute("UPDATE files SET status=?,sha256=?,parser=?,note=? WHERE id=?",
                       (state, sha, info.get("parser", "unknown"), json.dumps(info, ensure_ascii=False), row["id"]))
            db.commit()
        except (Exception, KeyboardInterrupt) as exc:
            db.rollback()
            state = "pending" if isinstance(exc, (TimeoutError, KeyboardInterrupt)) else "needs_adapter" if isinstance(exc, (NotImplementedError, ImportError)) else "error"
            db.execute("UPDATE files SET status=?,note=? WHERE id=?", (state, str(exc)[:1500], row["id"]))
            db.commit()
            if isinstance(exc, (TimeoutError, KeyboardInterrupt)):
                break
    return {"attempted_files": attempted, "scheduled_input_bytes": total_bytes,
            "elapsed_seconds": round(time.monotonic() - started, 3), "coverage": status(db)}


def current_clause():
    return "f.status IN ('indexed','partial') AND c.sha256=f.sha256"


def status(db):
    states = {r[0]: {"files": r[1], "bytes": r[2]} for r in db.execute("SELECT status,count(*),coalesce(sum(size),0) FROM files GROUP BY status")}
    chunks = db.execute("SELECT count(*) FROM chunks c JOIN files f ON f.id=c.file_id WHERE " + current_clause()).fetchone()[0]
    reviewed = db.execute("SELECT count(*) FROM reviews r JOIN chunks c ON c.id=r.chunk_id JOIN files f ON f.id=c.file_id WHERE " + current_clause()).fetchone()[0]
    duplicates = db.execute("SELECT coalesce(sum(n-1),0) FROM (SELECT count(*) n FROM files WHERE sha256 IS NOT NULL AND status IN ('indexed','partial') GROUP BY sha256 HAVING count(*)>1)").fetchone()[0]
    return {"schema": SCHEMA, "task_id": meta(db, "task_id"), "scan_state": meta(db, "scan_state"),
            "scan_counts": meta(db, "scan_counts"), "by_status": states, "current_indexed_chunks": chunks,
            "recorded_reviewed_chunks": reviewed, "duplicate_content_files": duplicates,
            "search_mode": meta(db, "search_mode"),
            "note": "Inventory/index/review are distinct. Counts are not percent understood; live files may change after scan. Inspect sources again for final claims."}


def search(db, args):
    query = args.query.strip()
    if not query:
        raise ValueError("Search needs a literal term/phrase; use separate searches for synonyms.")
    if meta(db, "scan_state") != "complete":
        raise ValueError("Inventory incomplete; finish a scan before searching potentially stale data.")
    mode = meta(db, "search_mode")
    base = "SELECT c.id,c.file_id,c.sha256,c.locator,c.text,f.path,f.size,f.mtime,f.ctime FROM chunks c JOIN files f ON f.id=c.file_id "
    if mode == "fts5_trigram" and len(query) >= 3:
        sql = base + "JOIN search ON search.rowid=c.id WHERE " + current_clause() + " AND search MATCH ? ORDER BY c.id LIMIT ?"
        values = ('"' + query.replace('"', '""') + '"', args.limit + 1)
    else:
        if not args.allow_scan:
            raise ValueError("This query requires a disk scan (short term or missing trigram FTS). Use a longer term or --allow-scan with --seconds.")
        sql = base + "WHERE " + current_clause() + " AND instr(lower(c.text),lower(?))>0 ORDER BY c.id LIMIT ?"
        values = (query, args.limit + 1)
        mode = "literal_scan"
    deadline = time.monotonic() + args.seconds
    db.set_progress_handler(lambda: int(time.monotonic() > deadline), 1000)
    try:
        rows = list(db.execute(sql, values))
    except sqlite3.OperationalError as exc:
        raise ValueError("Search interrupted/failed; absence of results is NOT evidence of absence: " + str(exc)) from exc
    finally:
        db.set_progress_handler(None, 0)
    hits, stale = [], []
    for r in rows[:args.limit]:
        try:
            if signature(Path(r["path"])) != [r["size"], r["mtime"], r["ctime"]]:
                stale.append(r["file_id"])
                continue
        except OSError:
            stale.append(r["file_id"])
            continue
        hits.append({k: r[k] for k in ("id", "file_id", "sha256", "locator", "path", "text")})
    return {"query": query, "mode": mode, "hits": hits, "stale_file_ids": sorted(set(stale)),
            "more_hits": len(rows) > args.limit, "complete_corpus_recall": False,
            "note": "Literal matches in extracted text only; results are candidates, not verified claims. Search synonyms, adverse findings and excluded/failed sources separately."}


def review(db, args):
    if not args.note.strip():
        raise ValueError("Explain the inspected scope and unresolved limitations.")
    for cid in args.chunk:
        row = db.execute("SELECT f.*,c.sha256 chunk_sha FROM chunks c JOIN files f ON f.id=c.file_id WHERE c.id=? AND " + current_clause(), (cid,)).fetchone()
        if not row or signature(source_path(row)) != [row["size"], row["mtime"], row["ctime"]]:
            raise ValueError("Chunk is missing/stale; inspect the current source first.")
        db.execute("INSERT OR REPLACE INTO reviews VALUES (?,?,?)", (cid, args.note, time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())))
    db.commit()
    return {"recorded_chunks": args.chunk, "note": "This records your review assertion; it does not verify its truth."}


def mapped_import(db, args):
    row = db.execute("SELECT * FROM files WHERE id=?", (args.file_id,)).fetchone()
    if not row:
        raise ValueError("Unknown source id.")
    path = source_path(row)
    before = signature(path)
    if before != [row["size"], row["mtime"], row["ctime"]]:
        raise ValueError("Source changed; rescan before importing an extraction.")
    deadline = time.monotonic() + args.seconds
    sha = digest(path, deadline)
    if sha != args.source_sha256:
        raise ValueError("Extraction source checksum differs from original.")

    def segments():
        with args.segments.open("r", encoding="utf-8") as f:
            for line in iter(lambda: f.readline(128 * 1024), ""):
                if len(line) >= 128 * 1024:
                    raise ValueError("Adapter JSONL row too large.")
                item = json.loads(line)
                if item.get("source_sha256") != sha:
                    raise ValueError("Every segment must name the same source checksum.")
                yield item["locator"], item["text"]
    try:
        count = save_chunks(db, row, sha, segments(), args, deadline)
        if signature(path) != before:
            raise ValueError("Source changed during adapter import.")
        # External extraction scope cannot be mechanically verified: conservatively partial.
        db.execute("UPDATE files SET status='partial',sha256=?,parser=?,note=? WHERE id=?",
                   (sha, args.parser, args.scope, args.file_id))
        db.commit()
    except BaseException:
        db.rollback()
        raise
    return {"imported_chunks": count, "status": "partial", "scope": args.scope}


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="command", required=True)
    for name in ("init", "scan", "ingest", "status", "search", "review", "sources", "import", "snapshot"):
        s = sub.add_parser(name)
        s.add_argument("--workspace", type=Path, required=True)
        if name == "init":
            s.add_argument("--task-id", required=True)
            s.add_argument("--root", action="append", required=True)
            s.add_argument("--exclude", action="append", default=[])
        if name in ("ingest", "import"):
            s.add_argument("--max-chunks", type=int, default=100000)
        if name in ("ingest", "import", "search"):
            s.add_argument("--seconds", type=float, default=45)
        if name == "ingest":
            s.add_argument("--file-id", type=int, action="append", help="Process selected source IDs first; repeat for multiple files.")
            s.add_argument("--max-files", type=int, default=20)
            s.add_argument("--max-bytes", type=int, default=256 * 1024 * 1024)
            s.add_argument("--max-file-bytes", type=int, default=64 * 1024 * 1024)
            s.add_argument("--retry", action="store_true")
        if name == "search":
            s.add_argument("query")
            s.add_argument("--limit", type=int, default=10)
            s.add_argument("--allow-scan", action="store_true")
        if name == "review":
            s.add_argument("--chunk", type=int, action="append", required=True)
            s.add_argument("--note", required=True)
        if name == "sources":
            s.add_argument("--after-id", type=int, default=0)
            s.add_argument("--limit", type=int, default=50)
            s.add_argument("--status")
        if name == "import":
            s.add_argument("--file-id", type=int, required=True)
            s.add_argument("--source-sha256", required=True)
            s.add_argument("--segments", type=Path, required=True)
            s.add_argument("--parser", required=True)
            s.add_argument("--scope", required=True)
        if name == "snapshot":
            s.add_argument("--output", type=Path, required=True)
    args = p.parse_args(argv)
    if args.command == 'ingest' and args.file_id and (len(args.file_id) > 500 or any(i <= 0 for i in args.file_id)):
        p.error('Use up to 500 positive source IDs per batch.')
    for field in ("max_chunks", "seconds", "max_files", "max_bytes", "max_file_bytes", "limit"):
        value = getattr(args, field, 1)
        if not 0 < value < float("inf"):
            p.error(field + " must be finite and positive")
    try:
        if args.command == "init":
            result = init(args)
        else:
            writing = args.command in ("scan", "ingest", "review", "import")
            with writer(args.workspace) if writing else contextlib.nullcontext():
                with contextlib.closing(connect(args.workspace)) as db:
                    if args.command == "scan": result = scan(db)
                    elif args.command == "ingest": result = ingest(db, args)
                    elif args.command == "status": result = status(db)
                    elif args.command == "search": result = search(db, args)
                    elif args.command == "review": result = review(db, args)
                    elif args.command == "import": result = mapped_import(db, args)
                    elif args.command == "snapshot":
                        if args.output.exists(): raise ValueError("Snapshot output exists; use a new versioned filename.")
                        args.output.parent.mkdir(parents=True, exist_ok=True)
                        with contextlib.closing(sqlite3.connect(args.output)) as dest: db.backup(dest)
                        result = {"snapshot": str(args.output.resolve()), "includes_original_files": False}
                    else:
                        sql = "SELECT * FROM files WHERE id>?"
                        params = [args.after_id]
                        if args.status: sql += " AND status=?"; params.append(args.status)
                        rows = [dict(r) for r in db.execute(sql + " ORDER BY id LIMIT ?", (*params, min(args.limit, 1000)))]
                        result = {"sources": rows, "next_after_id": rows[-1]["id"] if rows else None}
        emit(result)
        return 0
    except (Exception, KeyboardInterrupt) as exc:
        emit({"error": str(exc) or "Interrupted; completed file transactions remain saved.", "command": args.command})
        return 2


if __name__ == "__main__":
    sys.exit(main())
