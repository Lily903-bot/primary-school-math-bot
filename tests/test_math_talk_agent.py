import unittest

from math_talk_agent import generate_sales_talk


class GenerateSalesTalkTest(unittest.TestCase):
    def test_generates_parent_ready_speech_with_fixed_questions(self) -> None:
        response = generate_sales_talk(
            grade="三年级",
            region="上海",
            textbook_version="人教版",
            tags=["计算", "审题"],
        )

        self.assertEqual(response.grade, 3)
        self.assertEqual(response.tags, ("计算问题", "审题问题"))
        self.assertEqual([question.title for question in response.questions], ["多位数乘除法", "条件筛选"])
        self.assertIn("上海3年级", response.speech)
        self.assertIn("人教版", response.speech)
        self.assertIn("这些题目不会由 AI 临时生成", response.speech)

    def test_is_deterministic_for_same_inputs(self) -> None:
        first = generate_sales_talk(
            grade=5,
            region="北京",
            textbook_version="北师大版",
            tags=["应用题"],
        )
        second = generate_sales_talk(
            grade=5,
            region="北京",
            textbook_version="北师大版",
            tags=["应用题"],
        )

        self.assertEqual(first, second)
        self.assertEqual(first.questions[0].title, "工程与比例思维")

    def test_falls_back_to_grade_band_question_bank_for_unknown_tag(self) -> None:
        response = generate_sales_talk(
            grade=1,
            region="广州",
            textbook_version="苏教版",
            tags=["学习习惯"],
        )

        self.assertEqual(response.tags, ("学习习惯",))
        self.assertEqual(response.questions[0].title, "20以内进退位计算")

    def test_rejects_invalid_grade(self) -> None:
        with self.assertRaises(ValueError):
            generate_sales_talk(
                grade=7,
                region="成都",
                textbook_version="人教版",
                tags=["计算问题"],
            )


if __name__ == "__main__":
    unittest.main()
