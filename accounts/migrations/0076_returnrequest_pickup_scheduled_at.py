from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('accounts', '0075_remove_order_cancellation_request_fields'),
    ]

    operations = [
        migrations.AddField(
            model_name='returnrequest',
            name='pickup_scheduled_at',
            field=models.DateTimeField(blank=True, null=True),
        ),
    ]
