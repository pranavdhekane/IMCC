import asyncio

async def mark_attendance(student):
    print("Marking attendence for ",student)
    await asyncio.sleep(2)
    print("Marked attendence for ", student)

async def main():
    await asyncio.gather(
        mark_attendance("pranav"),
        mark_attendance("aanad")
    )

asyncio.run(main())

# task = asyncio.create_task(mark_attendance())
# other logic
# await task