from queue import Queue
from threading import Thread

from services.semantic_search import index_document
from database import Database

indexing_queue = Queue()

def enqueue_document(document_id):
    print(f"[Index Thread] Adding documement with id: {document_id} to index queue")

    indexing_queue.put(document_id)

def indexing_worker(db: Database):
    while True:
        next_document_id = indexing_queue.get()

        try:
            # Graceful shutdown checker
            if next_document_id is None:
                print(f"[Index Thread] Indexing worker is shut down.")
                break
            
            index_document(db, next_document_id)
            print(f"[Index Thread] Indexed documement with id: {next_document_id}")
        except Exception as e:
            print(f"[Index Thread] Worker error whilst indexing document with id {next_document_id}: {e}")
        finally: 
            indexing_queue.task_done()
            print(f"[Index Thread] Index list empty")

def start_indexing_worker(db: Database):
    print(f"[Index Thread] Index thread created")
    worker = Thread(target=indexing_worker, args=(db,))
    worker.start()
    return worker

def stop_indexing_worker(worker: Thread):
    # Sends shutdown sentinel to the indexing worker
    indexing_queue.put(None)
    worker.join()
