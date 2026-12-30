from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('blog_generator', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='blogpost',
            name='youtube_link',
            field=models.URLField(default=''),
            preserve_default=False,
        ),
    ]
