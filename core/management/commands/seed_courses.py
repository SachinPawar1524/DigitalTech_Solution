
from django.core.management.base import BaseCommand
from django.utils.text import slugify
from core.models import Course


COURSES = [
    {
        "title": "Data Science & Data Analytics",
        "duration": "8 Months",
        "fee": 40000,
        "description": (
            "Learn Data Science and Data Analytics with "
            "Python, Advanced Excel, SQL, Power BI, "
            "Statistics and Machine Learning."
        ),
    },
    {
        "title": "Java Full Stack Development",
        "duration": "6 Months",
        "fee": 30000,
        "description": (
            "Learn Java programming, frontend development, "
            "backend development, Spring Boot and MySQL."
        ),
    },
    {
        "title": "Python Full Stack Development",
        "duration": "6 Months",
        "fee": 30000,
        "description": (
            "Master Python, Django, HTML, CSS, JavaScript, "
            "MySQL and full stack project development."
        ),
    },
    {
        "title": "Web Development",
        "duration": "6 Months",
        "fee": 15000,
        "description": (
            "Learn HTML, CSS, JavaScript, Bootstrap, "
            "responsive web design and website development."
        ),
    },
    {
        "title": "Cyber Security",
        "duration": "6 Months",
        "fee": 15000,
        "description": (
            "Understand networking, Linux, cyber security "
            "fundamentals, ethical hacking concepts and "
            "practical security techniques."
        ),
    },
    {
            "title": "C & C++",
            "duration": "3 Months",
            "fee": 5000,
            "description": (
                "Learn the base of programming, Data Types, Looping Statements."
            ),
        },
]


class Command(BaseCommand):
    help = "Add or update DigitalTech Academy courses"

    def handle(self, *args, **kwargs):

        for item in COURSES:
            slug = slugify(item["title"])

            course, created = Course.objects.update_or_create(
                slug=slug,
                defaults={
                    "title": item["title"],
                    "duration": item["duration"],
                    "fee": item["fee"],
                    "mode": "Both Online & Offline",
                    "short_description": item["description"],
                    "is_active": True,
                }
            )

            if created:
                self.stdout.write(
                    self.style.SUCCESS(
                        f"Added: {course.title}"
                    )
                )
            else:
                self.stdout.write(
                    self.style.WARNING(
                        f"Updated: {course.title}"
                    )
                )

        self.stdout.write(
            self.style.SUCCESS(
                "All 5 DigitalTech courses are ready!"
            )
        )
