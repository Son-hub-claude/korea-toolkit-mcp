# packages: watchdog
# task: watch a folder for file changes
import shutil
import time
from pathlib import Path

from watchdog.events import FileSystemEventHandler, PatternMatchingEventHandler
from watchdog.observers import Observer

folder = Path("watched")
shutil.rmtree(folder, ignore_errors=True)
folder.mkdir()
events = []


class Recorder(PatternMatchingEventHandler):
    def __init__(self):
        super().__init__(patterns=["*.txt"], ignore_directories=True)

    def on_created(self, event):
        events.append(("created", event.src_path))

    def on_modified(self, event):
        events.append(("modified", event.src_path))

    def on_moved(self, event):
        events.append(("moved", event.dest_path))

    def on_deleted(self, event):
        events.append(("deleted", event.src_path))


observer = Observer()
observer.schedule(Recorder(), str(folder), recursive=True)
observer.start()
try:
    f = folder / "a.txt"
    f.write_text("one")
    time.sleep(0.3)
    f.write_text("two")
    time.sleep(0.3)
    f.rename(folder / "b.txt")
    time.sleep(0.3)
    (folder / "b.txt").unlink()
    time.sleep(0.5)
finally:
    observer.stop()
    observer.join()

for kind, path in events:
    print(kind, path)
print(len(events), "events")
