from django.db import models
from django.utils import timezone


class LFEQuestionnaire(models.Model):
    """LFE Questionnaire 2024 - Live in Field Experience - Independent University, Bangladesh"""
    
    # Student Information
    student_name = models.CharField(max_length=200, verbose_name="Name of Student")
    student_id = models.CharField(max_length=100, verbose_name="ID No", blank=True)
    lfe_venue = models.CharField(max_length=200, verbose_name="LFE Venue", blank=True)
    lfe_group = models.CharField(max_length=100, verbose_name="LFE Group", blank=True)
    village_name = models.CharField(max_length=200, verbose_name="Name of the Village", blank=True)
    union_name = models.CharField(max_length=200, verbose_name="Name of Union", blank=True)
    area_para = models.CharField(max_length=200, verbose_name="Area (Para)", blank=True)
    
    # Individual Information
    respondent_name = models.CharField(max_length=200, verbose_name="Name of the Respondent", blank=True)
    relationship_hh = models.CharField(max_length=100, verbose_name="Relationship with House Head", blank=True)
    religion = models.CharField(max_length=100, verbose_name="Religion", blank=True)
    
    # Part I: Demographic Status - Household Info (stored as JSON text)
    household_members = models.TextField(verbose_name="Household Information (Name, Age, Sex, Marital Status, Relationship, Schooling, Occupation)", help_text="Enter as comma-separated values", blank=True)
    
    # Q5: Gender and Education
    min_education_boys = models.CharField(max_length=200, verbose_name="Minimum level of education for boys", blank=True)
    min_education_girls = models.CharField(max_length=200, verbose_name="Minimum level of education for girls", blank=True)
    
    # Q6: Marriage Requirements
    min_age_male_marriage = models.IntegerField(verbose_name="Minimum age for male to get married", null=True, blank=True)
    min_age_female_marriage = models.IntegerField(verbose_name="Minimum age for female to get married", null=True, blank=True)
    min_education_male_marriage = models.CharField(max_length=100, verbose_name="Minimum education for male marriage", blank=True)
    min_education_female_marriage = models.CharField(max_length=100, verbose_name="Minimum education for female marriage", blank=True)
    
    # Q7: Female Activities (Yes/No for each)
    female_casting_vote = models.BooleanField(default=False, verbose_name="Female allowed: Casting vote")
    female_shopping = models.BooleanField(default=False, verbose_name="Female allowed: Shopping")
    female_visiting_relatives = models.BooleanField(default=False, verbose_name="Female allowed: Visiting relatives outside village")
    female_watching_tv = models.BooleanField(default=False, verbose_name="Female allowed: Watching TV")
    female_watching_movie = models.BooleanField(default=False, verbose_name="Female allowed: Watching VCR/Movie")
    female_travel_cities = models.BooleanField(default=False, verbose_name="Female allowed: Travel to other cities")
    female_going_doctor = models.BooleanField(default=False, verbose_name="Female allowed: Going to doctors/hospital")
    
    # Q8 & Q9: Post Liberation Changes
    positive_changes = models.TextField(verbose_name="Five positive changes during post liberation period", blank=True)
    negative_changes = models.TextField(verbose_name="Five negative changes during post liberation period", blank=True)
    
    # Part II: Social Status is covered above
    
    # Part III: Economic Status
    # Q10: Income Sources (simplified - can be expanded)
    income_sources = models.TextField(verbose_name="Family income sources and occupation details", help_text="List all sources with location, type, and amount")
    
    # Q11: House Type
    house_roof_type = models.CharField(max_length=100, verbose_name="Roof type (Tin/Bamboo Thatch/Wood/Concrete/Others)")
    house_wall_type = models.CharField(max_length=100, verbose_name="Wall type (Tin/Bamboo Thatch/Wood/Concrete/Others)")
    house_floor_type = models.CharField(max_length=100, verbose_name="Floor type (Earth/Concrete/Others)")
    
    # Q12: Dwelling Area
    total_dwelling_area = models.CharField(max_length=100, verbose_name="Total area of dwelling")
    
    # Q13: Land Amount
    land_owned_agriculture = models.CharField(max_length=100, verbose_name="Agricultural land owned", blank=True)
    land_rented_in_agriculture = models.CharField(max_length=100, verbose_name="Agricultural land rented in", blank=True)
    land_rented_out_agriculture = models.CharField(max_length=100, verbose_name="Agricultural land rented out", blank=True)
    land_owned_homestead = models.CharField(max_length=100, verbose_name="Homestead land owned", blank=True)
    land_owned_pond = models.CharField(max_length=100, verbose_name="Pond land owned", blank=True)
    land_owned_orchard = models.CharField(max_length=100, verbose_name="Orchard land owned", blank=True)
    
    # Q14: Cultivation
    cultivation_frequency = models.CharField(max_length=200, verbose_name="How many times cultivate land per year", blank=True)
    
    # Q15: Farm Product Sufficiency
    farm_product_sufficiency = models.CharField(max_length=50, choices=[
        ('not_sufficient', 'Not Sufficient'),
        ('sufficient', 'Sufficient'),
        ('more_than_sufficient', 'More than Sufficient')
    ], verbose_name="Farm products sufficient for family?", blank=True)
    
    # Q16: Income Sources (when land absent)
    alternative_income_sources = models.TextField(verbose_name="Alternative income sources when farm products insufficient", blank=True)
    
    # Q17: Borrowing Details
    borrowing_details = models.TextField(verbose_name="Borrowing sources, amount, and interest rate", blank=True)
    
    # Health and Sanitation Questions (from later pages)
    waste_disposal_location = models.CharField(max_length=200, verbose_name="Where do you dispose waste?", blank=True)
    cooking_fuel_type = models.CharField(max_length=200, verbose_name="Fuel type for cooking", blank=True)
    health_care_destination = models.TextField(verbose_name="Where do you go for treatment?", blank=True)
    health_service_problems = models.TextField(verbose_name="Problems with Government Health Care Service", blank=True)
    
    # Administrative
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = "LFE Questionnaire"
        verbose_name_plural = "LFE Questionnaires"
    
    def __str__(self):
        return f"{self.respondent_name} - {self.village_name} - {self.created_at.strftime('%Y-%m-%d')}"
