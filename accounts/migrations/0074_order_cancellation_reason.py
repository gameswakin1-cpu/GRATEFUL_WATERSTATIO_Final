from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('accounts', '0073_vercel_private_all_media'),
    ]

    operations = [
        migrations.AddField(
            model_name='order',
            name='cancellation_reason',
            field=models.TextField(blank=True, default=''),
        ),
    ]
