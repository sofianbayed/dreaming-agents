import shutil
from dotenv import load_dotenv

from src.transcripts import CookbookTranscriptLoader
from src.workflow import Workflow

load_dotenv()

shutil.rmtree("data/memory", ignore_errors=True)  # start from an empty memory

transcripts = CookbookTranscriptLoader("data/cookbook/transcripts").load()
workflow = Workflow(max_concurrency=4)

report = workflow.run(transcripts)

print(f"Analyzed {report['analyzed']}, failed: {report['failed'] or 'none'}")
print(report["organizer"])