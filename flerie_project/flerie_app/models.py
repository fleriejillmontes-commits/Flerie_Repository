from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils import timezone


class Profile(models.Model):
    """Personal profile information"""
    name = models.CharField(max_length=100, default="Sophia Isabelle Reyes")
    tagline = models.CharField(max_length=200, default="UI/UX Designer & Creative Developer")
    intro = models.TextField(
        default="I craft beautiful digital experiences that blend thoughtful design with clean, purposeful code — turning ideas into products people love to use.")
    profile_photo = models.ImageField(upload_to='profile/', blank=True, null=True)
    available_for_work = models.BooleanField(default=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Profile"
        verbose_name_plural = "Profile"


class About(models.Model):
    """About section content"""
    background = models.TextField(help_text="Your professional background")
    goals = models.TextField(help_text="Your career goals and aspirations")
    design_philosophy = models.TextField(blank=True, help_text="Your design philosophy")
    development_approach = models.TextField(blank=True, help_text="Your development approach")
    what_drives_me = models.TextField(blank=True, help_text="What motivates you")

    def __str__(self):
        return "About Me"

    class Meta:
        verbose_name = "About"
        verbose_name_plural = "About"


class SkillCategory(models.Model):
    """Category for skills (e.g., Frontend, Backend, Design)"""
    name = models.CharField(max_length=50)
    icon = models.CharField(max_length=10, help_text="Emoji icon (e.g., 🎨, ⚙️, 🗄️)", default="💡")
    order = models.IntegerField(default=0, help_text="Order to display categories")

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['order']
        verbose_name = "Skill Category"
        verbose_name_plural = "Skill Categories"


class Skill(models.Model):
    """Individual skill with proficiency level"""
    category = models.ForeignKey(SkillCategory, on_delete=models.CASCADE, related_name='skills')
    name = models.CharField(max_length=100)
    proficiency = models.IntegerField(
        validators=[MinValueValidator(0), MaxValueValidator(100)],
        help_text="Proficiency percentage (0-100)"
    )
    order = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.name} - {self.proficiency}%"

    class Meta:
        ordering = ['category', 'order']


class Project(models.Model):
    """Project portfolio items"""
    STATUS_CHOICES = [
        ('completed', 'Completed'),
        ('in_progress', 'In Progress'),
        ('planned', 'Planned'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='completed')
    icon = models.CharField(max_length=10, help_text="Emoji icon for project", default="🚀")
    technologies = models.TextField(help_text="Comma-separated list of technologies")
    github_url = models.URLField(blank=True, null=True)
    live_url = models.URLField(blank=True, null=True)
    image = models.ImageField(upload_to='projects/', blank=True, null=True)
    order = models.IntegerField(default=0)
    featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    def get_technologies_list(self):
        """Return technologies as a list"""
        return [tech.strip() for tech in self.technologies.split(',') if tech.strip()]

    class Meta:
        ordering = ['order', '-created_at']


class Pet(models.Model):
    """Pet information"""
    TYPE_CHOICES = [
        ('cat', 'Cat'),
        ('dog', 'Dog'),
        ('bird', 'Bird'),
        ('fish', 'Fish'),
        ('hamster', 'Hamster'),
        ('other', 'Other'),
    ]

    STATUS_CHOICES = [
        ('napping', 'Napping'),
        ('zooming', 'Zooming'),
        ('plotting', 'Plotting'),
        ('dancing', 'Dancing'),
        ('fabulous', 'Fabulous'),
        ('escaping', 'Escaping'),
        ('chilling', 'Chilling'),
    ]

    name = models.CharField(max_length=100)
    type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    breed = models.CharField(max_length=100, blank=True)
    age = models.CharField(max_length=50, help_text="e.g., 3 yrs")
    description = models.TextField()
    fun_fact = models.TextField(blank=True, help_text="Fun fact about the pet")

    # Personality stats (0-100)
    chaos_level = models.IntegerField(default=50, validators=[MinValueValidator(0), MaxValueValidator(100)])
    cuddle_level = models.IntegerField(default=50, validators=[MinValueValidator(0), MaxValueValidator(100)])
    energy_level = models.IntegerField(default=50, validators=[MinValueValidator(0), MaxValueValidator(100)])
    drama_level = models.IntegerField(default=50, validators=[MinValueValidator(0), MaxValueValidator(100)])
    smart_level = models.IntegerField(default=50, validators=[MinValueValidator(0), MaxValueValidator(100)])
    chill_level = models.IntegerField(default=50, validators=[MinValueValidator(0), MaxValueValidator(100)])

    # Traits as comma-separated text
    traits = models.TextField(help_text="Comma-separated personality traits")

    # Status and display
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='chilling')
    image = models.ImageField(upload_to='pets/', blank=True, null=True)
    featured = models.BooleanField(default=False, help_text="Mark as featured pet")
    order = models.IntegerField(default=0)

    def __str__(self):
        return self.name

    def get_traits_list(self):
        """Return traits as a list"""
        return [trait.strip() for trait in self.traits.split(',') if trait.strip()]

    class Meta:
        ordering = ['order', 'name']


class Education(models.Model):
    """Education and certifications"""
    degree = models.CharField(max_length=200)
    school = models.CharField(max_length=200)
    year = models.CharField(max_length=50, help_text="e.g., 2019 – 2023")
    description = models.TextField(blank=True)
    icon = models.CharField(max_length=10, default="🎓", help_text="Emoji icon")
    order = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.degree} - {self.school}"

    class Meta:
        ordering = ['order']
        verbose_name_plural = "Education"


class ContactInfo(models.Model):
    """Contact information"""
    email = models.EmailField()
    location = models.CharField(max_length=200, blank=True)
    github_url = models.URLField(blank=True, null=True)
    linkedin_url = models.URLField(blank=True, null=True)
    twitter_url = models.URLField(blank=True, null=True)
    dribbble_url = models.URLField(blank=True, null=True)
    instagram_url = models.URLField(blank=True, null=True)

    def __str__(self):
        return "Contact Information"

    class Meta:
        verbose_name = "Contact Info"
        verbose_name_plural = "Contact Info"


class ContactMessage(models.Model):
    """Contact form submissions"""
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.name} - {self.subject}"

    class Meta:
        ordering = ['-created_at']


class SiteSettings(models.Model):
    """Global site settings"""
    site_title = models.CharField(max_length=100, default="Portfolio")
    site_description = models.TextField(default="My personal portfolio website")
    favicon = models.ImageField(upload_to='site/', blank=True, null=True)

    # Stats display
    years_experience = models.IntegerField(default=4)
    projects_count = models.IntegerField(default=32)
    clients_count = models.IntegerField(default=18)

    def __str__(self):
        return "Site Settings"

    class Meta:
        verbose_name = "Site Setting"
        verbose_name_plural = "Site Settings"