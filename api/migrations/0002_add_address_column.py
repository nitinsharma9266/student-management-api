from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('api', '0001_initial'),
    ]

    operations = [
        migrations.RunSQL(
            sql="ALTER TABLE api_student ADD COLUMN address TEXT NOT NULL DEFAULT '';",
            reverse_sql="ALTER TABLE api_student DROP COLUMN address;",
        ),
    ]