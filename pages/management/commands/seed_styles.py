from django.core.management.base import BaseCommand
from pages.models import ArchitectureStyle

STYLES = [
    ("Client-Server Architecture", "Distributed Architecture", "Clients send requests to a central server, which processes them and returns responses.", "Web applications and online banking"),
    ("Layered Architecture", "Structural Architecture", "The system is divided into layers, each with a clear responsibility and defined communication with other layers.", "Enterprise applications"),
    ("Microservices Architecture", "Distributed Architecture", "An application is divided into small independent services that communicate through APIs or messaging.", "E-commerce platforms"),
    ("Peer-to-Peer Architecture", "Distributed Architecture", "Each node can act as both a client and a server, sharing resources directly with other nodes.", "Peer-to-peer file sharing"),
    ("Event-Driven Architecture", "Communication Architecture", "Components communicate by producing and responding to events, allowing loose coupling.", "Real-time notification systems"),
    ("Pipe and Filter Architecture", "Data Processing Architecture", "Data flows through a sequence of independent processing filters connected by pipes.", "Data processing pipelines"),
    ("Service-Oriented Architecture", "Distributed Architecture", "Business functionality is organized as reusable services with defined interfaces.", "Large enterprise systems"),
    ("REST Architecture", "Web Architecture", "Resources are identified by URLs and manipulated through standard HTTP methods such as GET, POST, PUT and DELETE.", "Web APIs and mobile applications"),
]

class Command(BaseCommand):
    help = "Insert the initial ArchStyle learning examples without duplicating existing records."

    def handle(self, *args, **options):
        created = 0
        for name, category, description, example in STYLES:
            _, was_created = ArchitectureStyle.objects.get_or_create(
                name=name,
                defaults={"category": category, "description": description, "example": example},
            )
            created += int(was_created)
        self.stdout.write(self.style.SUCCESS(f"Seed complete. Added {created} new architecture styles."))
