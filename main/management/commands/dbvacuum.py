from django.core.management import BaseCommand
from django.core.management import call_command
from django.db import connection

import time
import logging

logger = logging.getLogger(__name__)

class Command(BaseCommand):
    help = "This command start PostgreSQL VACUUM command on Article and MainAuthor tables, for GIN update"

    def handle(self, *args, **options):
        start = time.perf_counter_ns()
        old_autocommit = connection.get_autocommit()

        try:
            connection.set_autocommit(True)

            with connection.cursor() as cursor:
                cursor.execute('VACUUM "Artical"')
                cursor.execute('VACUUM "ArticleMainAuthor"')
        except Exception as exc:
            logger.warning(f"Something went wrong with vacuum: {exc}")

        finally:
            connection.set_autocommit(old_autocommit)

        logger.info(f"VACUUM command run in {(time.perf_counter_ns() - start) / 1000000}ms")
