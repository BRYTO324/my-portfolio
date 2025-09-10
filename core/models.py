from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils.text import slugify

class Project(models.Model):
    PROJECT_TYPES = (
        ('frontend', 'Frontend'),
        ('backend', 'Backend'),
        ('fullstack', 'Fullstack'),
    )
    
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    description = models.TextField()
    detailed_description = models.TextField(blank=True)
    project_type = models.CharField(max_length=20, choices=PROJECT_TYPES, default='fullstack')
    technologies = models.CharField(max_length=300, help_text="Comma-separated list of technologies used")
    image = models.ImageField(upload_to='projects/', blank=True, null=True)
    image_alt = models.CharField(max_length=200, blank=True)
    live_url = models.URLField(blank=True)
    github_url = models.URLField(blank=True)
    featured = models.BooleanField(default=False)
    completion_date = models.DateField(blank=True, null=True)
    display_order = models.PositiveIntegerField(default=0)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['display_order', '-completion_date']
    
    def _str_(self):
        return self.title
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)
    
    def technologies_list(self):
        return [tech.strip() for tech in self.technologies.split(',')]

class Service(models.Model):
    title = models.CharField(max_length=200)
    icon_class = models.CharField(max_length=100, help_text="Font Awesome icon class (e.g., 'fas fa-laptop-code')")
    description = models.TextField()
    detailed_description = models.TextField(blank=True)
    features = models.TextField(help_text="One feature per line")
    display_order = models.PositiveIntegerField(default=0)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['display_order', 'title']
    
    def _str_(self):
        return self.title
    
    def features_list(self):
        return [feature.strip() for feature in self.features.split('\n') if feature.strip()]

class Testimonial(models.Model):
    client_name = models.CharField(max_length=200)
    client_position = models.CharField(max_length=200)
    client_company = models.CharField(max_length=200, blank=True)
    client_image = models.ImageField(upload_to='testimonials/', blank=True, null=True)
    content = models.TextField()
    rating = models.PositiveIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        help_text="Rating from 1 to 5 stars"
    )
    project = models.ForeignKey(Project, on_delete=models.SET_NULL, null=True, blank=True, related_name='testimonials')
    featured = models.BooleanField(default=False)
    display_order = models.PositiveIntegerField(default=0)
    created = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['display_order', '-created']
    
    def _str_(self):
        return f"Testimonial from {self.client_name}"

class Skill(models.Model):
    SKILL_CATEGORIES = (
        ('frontend', 'Frontend Development'),
        ('backend', 'Backend Development'),
        ('database', 'Database & DevOps'),
        ('other', 'Other Skills'),
    )
    
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=20, choices=SKILL_CATEGORIES)
    proficiency = models.PositiveIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(100)],
        help_text="Proficiency percentage from 1 to 100"
    )
    display_order = models.PositiveIntegerField(default=0)
    created = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['category', 'display_order', 'name']
    
    def _str_(self):
        return f"{self.name} ({self.proficiency}%)"

class ContactSubmission(models.Model):
    STATUS_CHOICES = (
        ('new', 'New'),
        ('read', 'Read'),
        ('replied', 'Replied'),
        ('archived', 'Archived'),
    )
    
    name = models.CharField(max_length=200)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    ip_address = models.GenericIPAddressField(blank=True, null=True)
    user_agent = models.TextField(blank=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='new')
    created = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created']
        verbose_name_plural = 'Contact submissions'
    
    def _str_(self):
        return f"Contact from {self.name} - {self.subject}"

class SiteConfiguration(models.Model):
    site_name = models.CharField(max_length=200, default="John Doe Portfolio")
    site_description = models.TextField(default="Professional Fullstack Developer Portfolio")
    admin_email = models.EmailField(default="admin@example.com")
    contact_email = models.EmailField(default="contact@example.com")
    phone_number = models.CharField(max_length=20, blank=True)
    address = models.TextField(blank=True)
    twitter_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    github_url = models.URLField(blank=True)
    instagram_url = models.URLField(blank=True)
    resume = models.FileField(upload_to='site/', blank=True, null=True)
    updated = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Site Configuration"
        verbose_name_plural = "Site Configuration"
    
    def _str_(self):
        return "Site Configuration"
    
    def save(self, *args, **kwargs):
        # Ensure only one instance exists
        self.pk = 1
        super().save(*args, **kwargs)
    
    @classmethod
    def load(cls):
        obj, created = cls.objects.get_or_create(pk=1)
        return obj