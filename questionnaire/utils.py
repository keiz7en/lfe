from io import BytesIO
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT


def generate_pdf(questionnaire):
    """Generate PDF from questionnaire data"""
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter, topMargin=0.5*inch, bottomMargin=0.5*inch)
    
    # Container for the 'Flowable' objects
    elements = []
    
    # Define styles
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=18,
        textColor=colors.HexColor('#003366'),
        spaceAfter=20,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=14,
        textColor=colors.HexColor('#003366'),
        spaceAfter=10,
        spaceBefore=15,
        fontName='Helvetica-Bold'
    )
    
    normal_style = styles['Normal']
    
    # Title
    title = Paragraph("Survey Questionnaire - Live in Field Experience 2024 (SUMMER)", title_style)
    elements.append(title)
    subtitle = Paragraph("Independent University, Bangladesh", ParagraphStyle(
        'Subtitle',
        parent=styles['Normal'],
        fontSize=12,
        alignment=TA_CENTER,
        spaceAfter=20
    ))
    elements.append(subtitle)
    elements.append(Spacer(1, 0.2*inch))
    
    # Submission info
    submission_data = [
        ['Submission ID:', f'#{questionnaire.id}'],
        ['Submission Date:', questionnaire.created_at.strftime('%B %d, %Y at %H:%M:%S')],
    ]
    submission_table = Table(submission_data, colWidths=[2*inch, 4*inch])
    submission_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#cccccc')),
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    elements.append(submission_table)
    elements.append(Spacer(1, 0.3*inch))
    
    # Student Information
    elements.append(Paragraph("Student Information", heading_style))
    elements.append(Spacer(1, 0.1*inch))
    
    student_data = []
    if questionnaire.student_name:
        student_data.append(['Name of Student:', questionnaire.student_name])
    if questionnaire.student_id:
        student_data.append(['ID No:', questionnaire.student_id])
    if questionnaire.lfe_venue:
        student_data.append(['LFE Venue:', questionnaire.lfe_venue])
    if questionnaire.lfe_group:
        student_data.append(['LFE Group:', questionnaire.lfe_group])
    if questionnaire.village_name:
        student_data.append(['Name of the Village:', questionnaire.village_name])
    if questionnaire.union_name:
        student_data.append(['Name of Union:', questionnaire.union_name])
    if questionnaire.area_para:
        student_data.append(['Area (Para):', questionnaire.area_para])
    
    if student_data:
        student_table = create_data_table(student_data)
        elements.append(student_table)
        elements.append(Spacer(1, 0.2*inch))
    
    # Individual Information
    individual_data = []
    if questionnaire.respondent_name:
        individual_data.append(['Name of Respondent:', questionnaire.respondent_name])
    if questionnaire.relationship_hh:
        individual_data.append(['Relationship with H.H.:', questionnaire.relationship_hh])
    if questionnaire.religion:
        individual_data.append(['Religion:', questionnaire.religion])
    
    if individual_data:
        elements.append(Paragraph("Individual Information", heading_style))
        elements.append(Spacer(1, 0.1*inch))
        individual_table = create_data_table(individual_data)
        elements.append(individual_table)
        elements.append(Spacer(1, 0.2*inch))
    
    # PART I: DEMOGRAPHIC STATUS
    demographic_data = []
    if questionnaire.household_members:
        demographic_data.append(['No. of H.H. members:', questionnaire.household_members])
    if questionnaire.min_education_boys:
        demographic_data.append(['Min education for boys:', questionnaire.min_education_boys])
    if questionnaire.min_education_girls:
        demographic_data.append(['Min education for girls:', questionnaire.min_education_girls])
    if questionnaire.min_age_male_marriage is not None:
        demographic_data.append(['Min age for male marriage:', str(questionnaire.min_age_male_marriage)])
    if questionnaire.min_age_female_marriage is not None:
        demographic_data.append(['Min age for female marriage:', str(questionnaire.min_age_female_marriage)])
    if questionnaire.min_education_male_marriage:
        demographic_data.append(['Min education for male marriage:', questionnaire.min_education_male_marriage])
    if questionnaire.min_education_female_marriage:
        demographic_data.append(['Min education for female marriage:', questionnaire.min_education_female_marriage])
    
    # Female activities
    female_activities = []
    if questionnaire.female_casting_vote:
        female_activities.append('Casting Vote')
    if questionnaire.female_shopping:
        female_activities.append('Shopping')
    if questionnaire.female_visiting_relatives:
        female_activities.append('Visiting Relatives')
    if questionnaire.female_watching_tv:
        female_activities.append('Watching TV')
    if questionnaire.female_watching_movie:
        female_activities.append('Watching VCR/Movie')
    if questionnaire.female_travel_cities:
        female_activities.append('Travel to Other Cities')
    if questionnaire.female_going_doctor:
        female_activities.append('Going to Doctors/Hospital')
    
    if female_activities:
        demographic_data.append(['Female can do alone:', ', '.join(female_activities)])
    
    if demographic_data:
        elements.append(Paragraph("PART I: DEMOGRAPHIC STATUS", heading_style))
        elements.append(Spacer(1, 0.1*inch))
        demographic_table = create_data_table(demographic_data)
        elements.append(demographic_table)
        elements.append(Spacer(1, 0.2*inch))
    
    # PART II: SOCIAL STATUS
    social_data = []
    if questionnaire.positive_changes:
        social_data.append(['Positive changes after liberation:', questionnaire.positive_changes])
    if questionnaire.negative_changes:
        social_data.append(['Negative changes after liberation:', questionnaire.negative_changes])
    
    if social_data:
        elements.append(Paragraph("PART II: SOCIAL STATUS", heading_style))
        elements.append(Spacer(1, 0.1*inch))
        social_table = create_data_table(social_data)
        elements.append(social_table)
        elements.append(Spacer(1, 0.2*inch))
    
    # Page break for economic and health sections
    if social_data or demographic_data:
        elements.append(PageBreak())
    
    # PART III: ECONOMIC STATUS
    economic_data = []
    if questionnaire.income_sources:
        economic_data.append(['Source(s) of Income:', questionnaire.income_sources])
    if questionnaire.house_roof_type:
        economic_data.append(['Roof type:', questionnaire.house_roof_type])
    if questionnaire.house_wall_type:
        economic_data.append(['Wall type:', questionnaire.house_wall_type])
    if questionnaire.house_floor_type:
        economic_data.append(['Floor type:', questionnaire.house_floor_type])
    if questionnaire.total_dwelling_area:
        economic_data.append(['Total dwelling area:', questionnaire.total_dwelling_area])
    if questionnaire.land_owned_agriculture:
        economic_data.append(['Land owned (agriculture):', questionnaire.land_owned_agriculture])
    if questionnaire.land_rented_in_agriculture:
        economic_data.append(['Land rented in (agriculture):', questionnaire.land_rented_in_agriculture])
    if questionnaire.land_rented_out_agriculture:
        economic_data.append(['Land rented out (agriculture):', questionnaire.land_rented_out_agriculture])
    if questionnaire.land_owned_homestead:
        economic_data.append(['Land owned (homestead):', questionnaire.land_owned_homestead])
    if questionnaire.land_owned_pond:
        economic_data.append(['Land owned (pond):', questionnaire.land_owned_pond])
    if questionnaire.land_owned_orchard:
        economic_data.append(['Land owned (orchard):', questionnaire.land_owned_orchard])
    if questionnaire.cultivation_frequency:
        economic_data.append(['Cultivation frequency:', questionnaire.cultivation_frequency])
    if questionnaire.farm_product_sufficiency:
        economic_data.append(['Farm product sufficiency:', questionnaire.farm_product_sufficiency])
    if questionnaire.alternative_income_sources:
        economic_data.append(['Alternative income sources:', questionnaire.alternative_income_sources])
    if questionnaire.borrowing_details:
        economic_data.append(['Borrowing details:', questionnaire.borrowing_details])
    
    if economic_data:
        elements.append(Paragraph("PART III: ECONOMIC STATUS", heading_style))
        elements.append(Spacer(1, 0.1*inch))
        economic_table = create_data_table(economic_data)
        elements.append(economic_table)
        elements.append(Spacer(1, 0.2*inch))
    
    # HEALTH AND SANITATION
    health_data = []
    if questionnaire.waste_disposal_location:
        health_data.append(['Waste disposal location:', questionnaire.waste_disposal_location])
    if questionnaire.cooking_fuel_type:
        health_data.append(['Cooking fuel type:', questionnaire.cooking_fuel_type])
    if questionnaire.health_care_destination:
        health_data.append(['Health care destination:', questionnaire.health_care_destination])
    if questionnaire.health_service_problems:
        health_data.append(['Health service problems:', questionnaire.health_service_problems])
    
    if health_data:
        elements.append(Paragraph("HEALTH AND SANITATION", heading_style))
        elements.append(Spacer(1, 0.1*inch))
        health_table = create_data_table(health_data)
        elements.append(health_table)
    
    # Build PDF
    doc.build(elements)
    
    # Get the value of the BytesIO buffer and return it
    pdf = buffer.getvalue()
    buffer.close()
    return pdf


def create_data_table(data):
    """Helper function to create formatted data tables"""
    table = Table(data, colWidths=[2.5*inch, 4*inch])
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#cccccc')),
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
        ('ALIGN', (0, 0), (0, -1), 'LEFT'),
        ('ALIGN', (1, 0), (1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTNAME', (1, 0), (1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ]))
    return table
