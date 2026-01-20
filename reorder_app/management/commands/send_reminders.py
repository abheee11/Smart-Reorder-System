from django.core.management.base import BaseCommand
from django.utils import timezone
from django.core.mail import send_mail
from reorder_app.models import Product

class Command(BaseCommand):
    help = 'Check due reorders and send email reminders to users'

    def handle(self, *args, **kwargs):
        today = timezone.now().date()
        # Find products whose next reorder date is today or has passed
        due_products = Product.objects.filter(next_reorder_date__lte=today)
        
        count = 0
        for product in due_products:
            if product.user.email:
                subject = f'⏰ Time to Reorder: {product.name}'
                message = (
                    f"Hi {product.user.username},\n\n"
                    f"Based on your usage frequency, it's time to reorder your {product.name}.\n"
                    f"You can buy it here: {product.link}\n\n"
                    f"Stay organized!\n- Smart Reorder Team"
                )
                
                try:
                    send_mail(
                        subject=subject,
                        message=message,
                        from_email='noreply@smartreorder.com',
                        recipient_list=[product.user.email],
                        fail_silently=False,
                    )
                    count += 1
                except Exception as e:
                    self.stdout.write(self.style.ERROR(f"Failed to send email to {product.user.email}: {str(e)}"))
        
        self.stdout.write(self.style.SUCCESS(f"Successfully processed {due_products.count()} products and sent {count} emails."))
