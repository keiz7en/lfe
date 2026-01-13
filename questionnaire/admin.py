from django.contrib import admin
from .models import LFEQuestionnaire


@admin.register(LFEQuestionnaire)
class LFEQuestionnaireAdmin(admin.ModelAdmin):
    list_display = ('respondent_name', 'village_name', 'student_name', 'created_at')
    list_filter = ('lfe_venue', 'religion', 'created_at')
    search_fields = ('respondent_name', 'student_name', 'village_name')
    date_hierarchy = 'created_at'
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Student Information', {
            'fields': ('student_name', 'student_id', 'lfe_venue', 'lfe_group', 
                      'village_name', 'union_name', 'area_para')
        }),
        ('Individual Information', {
            'fields': ('respondent_name', 'relationship_hh', 'religion')
        }),
        ('Demographic Status', {
            'fields': ('household_members', 'min_education_boys', 'min_education_girls',
                      'min_age_male_marriage', 'min_age_female_marriage',
                      'min_education_male_marriage', 'min_education_female_marriage',
                      'female_casting_vote', 'female_shopping', 'female_visiting_relatives',
                      'female_watching_tv', 'female_watching_movie', 'female_travel_cities',
                      'female_going_doctor')
        }),
        ('Social Status', {
            'fields': ('positive_changes', 'negative_changes')
        }),
        ('Economic Status', {
            'fields': ('income_sources', 'house_roof_type', 'house_wall_type', 'house_floor_type',
                      'total_dwelling_area', 'land_owned_agriculture', 'land_rented_in_agriculture',
                      'land_rented_out_agriculture', 'land_owned_homestead', 'land_owned_pond',
                      'land_owned_orchard', 'cultivation_frequency', 'farm_product_sufficiency',
                      'alternative_income_sources', 'borrowing_details')
        }),
        ('Health and Sanitation', {
            'fields': ('waste_disposal_location', 'cooking_fuel_type', 'health_care_destination',
                      'health_service_problems')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at')
        }),
    )
