# Source - https://stackoverflow.com/a/5943293
# Posted by Zach Kelling, modified by community. See post 'Timeline' for change history
# Retrieved 2026-12-21, License - CC BY-SA 4.0

from django.core.cache import cache
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        cache.clear()
        self.stdout.write("Cleared cache\n")
