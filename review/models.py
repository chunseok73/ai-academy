from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models


class CurriculumTopic(models.Model):
    course = models.ForeignKey(
        "academy.Course", on_delete=models.PROTECT, related_name="review_topics",
        verbose_name="교육과정",
    )
    code = models.CharField("목차 번호", max_length=24)
    section = models.CharField("대분류", max_length=100)
    unit = models.CharField("중분류", max_length=100)
    title = models.CharField("소분류", max_length=100)
    order = models.PositiveIntegerField("표시 순서", default=0)
    # import_concept_cards 명령이 review/concept_cards/*.json 내용을 넣습니다.
    concept_card = models.JSONField("개념 카드", default=dict, blank=True)

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "복습 목차 항목"
        verbose_name_plural = "복습 목차 항목"
        constraints = [
            models.UniqueConstraint(fields=["course", "code"], name="unique_review_course_topic")
        ]

    @property
    def breadcrumb(self):
        return f"{self.section} → {self.unit} → {self.title}"

    def __str__(self):
        return f"{self.course} · {self.code} {self.breadcrumb}"


class CurriculumMaterial(models.Model):
    topic = models.ForeignKey(
        CurriculumTopic, on_delete=models.CASCADE, related_name="materials",
        verbose_name="복습 목차",
    )
    title = models.CharField("자료 제목", max_length=150)
    source_date = models.DateField("원본 자료 날짜")
    preparation = models.TextField("실습 준비", blank=True)
    source_location = models.CharField("개인 보관 위치", max_length=300, blank=True)
    order = models.PositiveIntegerField("표시 순서", default=0)

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "복습 참고 자료"
        verbose_name_plural = "복습 참고 자료"

    def __str__(self):
        return self.title


class Lesson(models.Model):
    offering = models.ForeignKey(
        "academy.Offering",
        on_delete=models.PROTECT,
        related_name="lessons",
        verbose_name="개설강좌",
    )
    topic = models.ForeignKey(
        CurriculumTopic, on_delete=models.SET_NULL, null=True, blank=True,
        related_name="lessons", verbose_name="복습 목차",
    )
    title = models.CharField("수업 제목", max_length=200)
    lesson_date = models.DateField("수업 날짜")
    description = models.TextField("수업 설명", blank=True)

    class Meta:
        ordering = ["lesson_date", "id"]
        verbose_name = "복습 수업"
        verbose_name_plural = "복습 수업"

    def clean(self):
        super().clean()
        if self.topic_id and self.offering_id and self.topic.course_id != self.offering.course_id:
            raise ValidationError({"topic": "개설강좌와 같은 교육과정의 목차를 선택하세요."})

    def __str__(self):
        return self.title


class Exercise(models.Model):
    lesson = models.ForeignKey(
        Lesson,
        on_delete=models.CASCADE,
        related_name="exercises",
        verbose_name="수업",
    )
    title = models.CharField("문제 제목", max_length=200)
    description = models.TextField("문제 설명")
    starter_code = models.TextField("시작 코드", blank=True)
    guidance = models.JSONField("단계별 도움", default=dict, blank=True)
    expected_output = models.TextField("예상 출력", blank=True)
    order = models.PositiveIntegerField("표시 순서", default=1)

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "실습 문제"
        verbose_name_plural = "실습 문제"

    def __str__(self):
        return self.title


class LearningProgress(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="learning_progress",
        verbose_name="학습자",
    )
    exercise = models.ForeignKey(
        Exercise,
        on_delete=models.CASCADE,
        related_name="progress_records",
        verbose_name="문제",
    )
    code = models.TextField("작성 코드", blank=True)
    is_completed = models.BooleanField("학습 완료", default=False)
    updated_at = models.DateTimeField("마지막 저장 시각", auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["user", "exercise"],
                name="unique_review_user_exercise",
            )
        ]
        verbose_name = "학습 기록"
        verbose_name_plural = "학습 기록"

    def __str__(self):
        return f"{self.user} / {self.exercise}"


class HintRecord(models.Model):
    progress = models.ForeignKey(
        LearningProgress,
        on_delete=models.CASCADE,
        related_name="hints",
        verbose_name="학습 기록",
    )
    stage = models.PositiveSmallIntegerField(
        "힌트 단계",
        choices=[
            (1, "개념"),
            (2, "접근 방법"),
            (3, "코드 점검"),
        ],
    )
    response = models.TextField("AI 힌트")
    created_at = models.DateTimeField("요청 시각", auto_now_add=True)

    class Meta:
        ordering = ["created_at", "id"]
        verbose_name = "힌트 기록"
        verbose_name_plural = "힌트 기록"

    def __str__(self):
        return f"{self.progress} / 힌트 {self.stage}"