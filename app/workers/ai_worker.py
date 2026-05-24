import cohere
import os
from dotenv import load_dotenv
from app.database import SessionLocal
from app.models import Task
from app.reflection.reflect import reflect_on_output
from app.memory.store import store_memory

load_dotenv()

co = cohere.ClientV2(os.getenv("COHERE_API_KEY"))

def process_task(task_id: str):
    db = SessionLocal()
    try:
        task = db.query(Task).filter(Task.id == task_id).first()
        if not task:
            return

        task.status = "processing"
        db.commit()

        if task.task_type == "summarize":
            response = co.chat(
                model="command-r7b-12-2024",
                messages=[
                    {"role": "user", "content": f"Summarize this text in 2-3 sentences:\n{task.input_text}"}
                ]
            )
            output = response.message.content[0].text

        elif task.task_type == "classify":
            response = co.chat(
                model="command-r7b-12-2024",
                messages=[
                    {"role": "user", "content": f"Classify this text as positive, negative, or neutral. Reply with one word only:\n{task.input_text}"}
                ]
            )
            output = response.message.content[0].text.strip()

        else:
            response = co.chat(
                model="command-r7b-12-2024",
                messages=[
                    {"role": "user", "content": task.input_text}
                ]
            )
            output = response.message.content[0].text.strip()

        task.output_text = output
        task.status = "completed"
        db.commit()

        reflection = reflect_on_output(task.task_type, task.input_text, output)
        print(f"Reflection: {reflection}")

        if reflection.get("is_worth_remembering"):
            store_memory(
                task_id=task.id,
                task_type=task.task_type,
                category=reflection.get("category", "general"),
                importance_score=reflection.get("importance_score", 5),
                input_text=task.input_text,
                output_text=output
            )

    except Exception as e:
        task.status = "failed"
        task.output_text = str(e)
        db.commit()

    finally:
        db.close()