import unittest

from logic import Task


class TestTask(unittest.TestCase):
    def test_task_saves_title_and_deadline(self):
        task = Task("Купить продукты", "2026-12-20")

        self.assertEqual(task.title, "Купить продукты")
        self.assertEqual(task.deadline, "2026-12-20")
        self.assertFalse(task.done)

    def test_task_can_start_completed(self):
        task = Task("Позвонить", "2026-12-15", done=True)

        self.assertTrue(task.done)


if __name__ == "__main__":
    unittest.main()