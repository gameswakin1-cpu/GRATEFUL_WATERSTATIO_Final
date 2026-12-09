from django.db import migrations, models


FIELD_NAMES = ('cancellation_reason', 'cancellation_status')


def remove_columns_if_present(apps, schema_editor):
    Order = apps.get_model('accounts', 'Order')
    with schema_editor.connection.cursor() as cursor:
        existing_columns = {
            column.name
            for column in schema_editor.connection.introspection.get_table_description(
                cursor,
                Order._meta.db_table,
            )
        }

    for field_name in FIELD_NAMES:
        field = Order._meta.get_field(field_name)
        if field.column in existing_columns:
            schema_editor.remove_field(Order, field)


def restore_columns_if_missing(apps, schema_editor):
    Order = apps.get_model('accounts', 'Order')
    with schema_editor.connection.cursor() as cursor:
        existing_columns = {
            column.name
            for column in schema_editor.connection.introspection.get_table_description(
                cursor,
                Order._meta.db_table,
            )
        }

    fields = (
        ('cancellation_reason', models.TextField(blank=True)),
        (
            'cancellation_status',
            models.CharField(
                choices=[
                    ('none', 'No request'),
                    ('pending', 'Pending review'),
                    ('approved', 'Approved'),
                    ('rejected', 'Rejected'),
                ],
                default='none',
                max_length=10,
            ),
        ),
    )
    for field_name, field in fields:
        if field_name not in existing_columns:
            field.set_attributes_from_name(field_name)
            field.model = Order
            schema_editor.add_field(Order, field)


class Migration(migrations.Migration):

    dependencies = [
        ('accounts', '0074_order_cancellation_reason_order_cancellation_status'),
    ]

    operations = [
        migrations.SeparateDatabaseAndState(
            database_operations=[
                migrations.RunPython(
                    remove_columns_if_present,
                    restore_columns_if_missing,
                ),
            ],
            state_operations=[
                migrations.RemoveField(
                    model_name='order',
                    name='cancellation_reason',
                ),
                migrations.RemoveField(
                    model_name='order',
                    name='cancellation_status',
                ),
            ],
        ),
    ]
