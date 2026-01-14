from io import BytesIO
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from datetime import datetime


def get_current_year_semester():
    """Get current year and semester based on current date"""
    now = datetime.now()
    year = now.year
    month = now.month
    
    # Determine semester based on month
    # January-April: SPRING
    # May-August: SUMMER
    # September-December: FALL
    if month <= 4:
        semester = "SPRING"
    elif month <= 8:
        semester = "SUMMER"
    else:
        semester = "FALL"
    
    return {
        'current_year': year,
        'current_semester': semester,
        'year_semester': f"{year} ({semester})"
    }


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
    
    # Get current year and semester
    year_semester_info = get_current_year_semester()
    
    # Title
    title = Paragraph(f"Survey Questionnaire - Live in Field Experience {year_semester_info['year_semester']}", title_style)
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
        ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#e6f2ff')),
        ('BACKGROUND', (1, 0), (1, -1), colors.white),
        ('TEXTCOLOR', (0, 0), (0, -1), colors.HexColor('#003366')),
        ('TEXTCOLOR', (1, 0), (1, -1), colors.black),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTNAME', (1, 0), (1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 10),
        ('TOPPADDING', (0, 0), (-1, -1), 10),
        ('LEFTPADDING', (0, 0), (-1, -1), 10),
        ('RIGHTPADDING', (0, 0), (-1, -1), 10),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#cccccc')),
        ('BOX', (0, 0), (-1, -1), 1.5, colors.HexColor('#003366')),
    ]))
    elements.append(submission_table)
    elements.append(Spacer(1, 0.3*inch))
    
    # Student Information
    elements.append(Paragraph("Student Information", heading_style))
    elements.append(Spacer(1, 0.1*inch))
    
    student_data = [
        ['Name of Student:', questionnaire.student_name or ''],
        ['ID No:', questionnaire.student_id or ''],
        ['LFE Venue:', questionnaire.lfe_venue or ''],
        ['LFE Group:', questionnaire.lfe_group or ''],
        ['Name of the Village:', questionnaire.village_name or ''],
        ['Name of Union:', questionnaire.union_name or ''],
        ['Area (Para):', questionnaire.area_para or '']
    ]
    
    student_table = create_data_table(student_data)
    elements.append(student_table)
    elements.append(Spacer(1, 0.2*inch))
    
    # Individual Information
    elements.append(Paragraph("Individual Information", heading_style))
    elements.append(Spacer(1, 0.1*inch))
    
    individual_data = [
        ['Name of Respondent:', questionnaire.respondent_name or ''],
        ['Relationship with H.H.:', questionnaire.relationship_hh or ''],
        ['Religion:', questionnaire.religion or '']
    ]
    
    individual_table = create_data_table(individual_data)
    elements.append(individual_table)
    elements.append(Spacer(1, 0.2*inch))
    
    # PART I: DEMOGRAPHIC STATUS
    elements.append(Paragraph("PART I: DEMOGRAPHIC STATUS", heading_style))
    elements.append(Spacer(1, 0.1*inch))
    
    # Household Members Table
    if questionnaire.household_members:
        # Parse household members
        members = questionnaire.household_members.split(';;')
        # Filter valid members - must contain '|' delimiter to be properly formatted data
        valid_members = []
        for member in members:
            member = member.strip()
            # Skip empty entries or entries that are just text like "none", "N/A", etc.
            if member and '|' in member:
                parts = member.split('|')
                # Check if at least the name field has content
                if parts[0].strip():
                    # Ensure we have 7 parts, pad with empty strings if needed
                    while len(parts) < 7:
                        parts.append('')
                    valid_members.append(parts[:7])
        
        # Only show the table if we have valid members
        if valid_members:
            elements.append(Paragraph("4. Household Information:", ParagraphStyle(
                'SubHeading',
                parent=styles['Normal'],
                fontSize=12,
                textColor=colors.HexColor('#003366'),
                spaceAfter=8,
                fontName='Helvetica-Bold'
            )))
            
            household_table_data = [['Name', 'Age', 'Sex', 'Marital', 'Relation', 'Schooling', 'Occupation']]
            household_table_data.extend(valid_members)
            
            # Create the household table
            household_table = Table(household_table_data, colWidths=[1.2*inch, 0.5*inch, 0.5*inch, 0.7*inch, 0.8*inch, 0.8*inch, 1*inch])
            household_table.setStyle(TableStyle([
                # Header row styling
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#003366')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 10),
                ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
                ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
                
                # Data rows styling
                ('BACKGROUND', (0, 1), (-1, -1), colors.white),
                ('TEXTCOLOR', (0, 1), (-1, -1), colors.black),
                ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
                ('FONTSIZE', (0, 1), (-1, -1), 9),
                ('ALIGN', (1, 1), (2, -1), 'CENTER'),  # Age and Sex centered
                
                # Grid and borders
                ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#cccccc')),
                ('BOX', (0, 0), (-1, -1), 1.5, colors.HexColor('#003366')),
                ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f0f0f0')]),
                ('TOPPADDING', (0, 0), (-1, -1), 6),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
                ('LEFTPADDING', (0, 0), (-1, -1), 4),
                ('RIGHTPADDING', (0, 0), (-1, -1), 4),
            ]))
            
            elements.append(household_table)
            elements.append(Spacer(1, 0.2*inch))
    
    # Other demographic data
    elements.append(Paragraph("5. Minimum Level of Education for Children", ParagraphStyle(
        'SubHeading',
        parent=styles['Normal'],
        fontSize=12,
        textColor=colors.HexColor('#003366'),
        spaceAfter=8,
        fontName='Helvetica-Bold'
    )))
    
    demographic_data = [
        ['Min education for boys:', questionnaire.min_education_boys or ''],
        ['Min education for girls:', questionnaire.min_education_girls or '']
    ]
    
    demographic_table = create_data_table(demographic_data)
    elements.append(demographic_table)
    elements.append(Spacer(1, 0.15*inch))
    
    # Q6: Marriage Requirements
    elements.append(Paragraph("6. Minimum Age and Education Level to Get Married", ParagraphStyle(
        'SubHeading',
        parent=styles['Normal'],
        fontSize=12,
        textColor=colors.HexColor('#003366'),
        spaceAfter=8,
        fontName='Helvetica-Bold'
    )))
    
    marriage_data = [
        ['Min age for male marriage:', str(questionnaire.min_age_male_marriage) if questionnaire.min_age_male_marriage is not None else ''],
        ['Min age for female marriage:', str(questionnaire.min_age_female_marriage) if questionnaire.min_age_female_marriage is not None else ''],
        ['Min education for male marriage:', questionnaire.min_education_male_marriage or ''],
        ['Min education for female marriage:', questionnaire.min_education_female_marriage or '']
    ]
    
    marriage_table = create_data_table(marriage_data)
    elements.append(marriage_table)
    elements.append(Spacer(1, 0.15*inch))
    
    # Female activities
    elements.append(Paragraph("7. Female Members Allowed Activities", ParagraphStyle(
        'SubHeading',
        parent=styles['Normal'],
        fontSize=12,
        textColor=colors.HexColor('#003366'),
        spaceAfter=8,
        fontName='Helvetica-Bold'
    )))
    
    female_activities_data = [
        ['Casting vote:', 'Yes' if questionnaire.female_casting_vote else 'No'],
        ['Shopping:', 'Yes' if questionnaire.female_shopping else 'No'],
        ['Visiting relatives outside village:', 'Yes' if questionnaire.female_visiting_relatives else 'No'],
        ['Watching TV:', 'Yes' if questionnaire.female_watching_tv else 'No'],
        ['Watching VCR/Movie:', 'Yes' if questionnaire.female_watching_movie else 'No'],
        ['Travel to other cities:', 'Yes' if questionnaire.female_travel_cities else 'No'],
        ['Going to doctors/hospital:', 'Yes' if questionnaire.female_going_doctor else 'No']
    ]
    
    female_table = create_data_table(female_activities_data)
    elements.append(female_table)
    elements.append(Spacer(1, 0.2*inch))
    
    # PART II: SOCIAL STATUS
    elements.append(Paragraph("PART II: SOCIAL STATUS", heading_style))
    elements.append(Spacer(1, 0.1*inch))
    
    elements.append(Paragraph("8. Five Positive Changes During Post Liberation Period", ParagraphStyle(
        'SubHeading',
        parent=styles['Normal'],
        fontSize=11,
        textColor=colors.HexColor('#003366'),
        spaceAfter=6,
        fontName='Helvetica-Bold'
    )))
    
    social_data = [
        ['Positive changes:', questionnaire.positive_changes or '']
    ]
    
    social_table = create_data_table(social_data)
    elements.append(social_table)
    elements.append(Spacer(1, 0.15*inch))
    
    elements.append(Paragraph("9. Five Negative Changes During Post Liberation Period", ParagraphStyle(
        'SubHeading',
        parent=styles['Normal'],
        fontSize=11,
        textColor=colors.HexColor('#003366'),
        spaceAfter=6,
        fontName='Helvetica-Bold'
    )))
    
    negative_data = [
        ['Negative changes:', questionnaire.negative_changes or '']
    ]
    
    negative_table = create_data_table(negative_data)
    elements.append(negative_table)
    elements.append(Spacer(1, 0.2*inch))
    
    # Page break for economic and health sections
    elements.append(PageBreak())
    
    # PART III: ECONOMIC STATUS
    elements.append(Paragraph("PART III: ECONOMIC STATUS", heading_style))
    elements.append(Spacer(1, 0.1*inch))
    
    elements.append(Paragraph("10. Family Income Sources", ParagraphStyle(
        'SubHeading',
        parent=styles['Normal'],
        fontSize=11,
        textColor=colors.HexColor('#003366'),
        spaceAfter=6,
        fontName='Helvetica-Bold'
    )))
    
    economic_data = [
        ['Source(s) of Income:', questionnaire.income_sources or '']
    ]
    
    economic_table = create_data_table(economic_data)
    elements.append(economic_table)
    elements.append(Spacer(1, 0.15*inch))
    
    elements.append(Paragraph("11. House Type", ParagraphStyle(
        'SubHeading',
        parent=styles['Normal'],
        fontSize=11,
        textColor=colors.HexColor('#003366'),
        spaceAfter=6,
        fontName='Helvetica-Bold'
    )))
    
    house_data = [
        ['Roof type:', questionnaire.house_roof_type or ''],
        ['Wall type:', questionnaire.house_wall_type or ''],
        ['Floor type:', questionnaire.house_floor_type or '']
    ]
    
    house_table = create_data_table(house_data)
    elements.append(house_table)
    elements.append(Spacer(1, 0.15*inch))
    
    elements.append(Paragraph("12. Total Area of Dwelling", ParagraphStyle(
        'SubHeading',
        parent=styles['Normal'],
        fontSize=11,
        textColor=colors.HexColor('#003366'),
        spaceAfter=6,
        fontName='Helvetica-Bold'
    )))
    
    dwelling_data = [
        ['Total dwelling area:', questionnaire.total_dwelling_area or '']
    ]
    
    dwelling_table = create_data_table(dwelling_data)
    elements.append(dwelling_table)
    elements.append(Spacer(1, 0.15*inch))
    
    elements.append(Paragraph("13. Total Amount of Land Occupied by Family", ParagraphStyle(
        'SubHeading',
        parent=styles['Normal'],
        fontSize=11,
        textColor=colors.HexColor('#003366'),
        spaceAfter=6,
        fontName='Helvetica-Bold'
    )))
    
    land_data = [
        ['Land owned (agriculture):', questionnaire.land_owned_agriculture or ''],
        ['Land rented in (agriculture):', questionnaire.land_rented_in_agriculture or ''],
        ['Land rented out (agriculture):', questionnaire.land_rented_out_agriculture or ''],
        ['Land owned (homestead):', questionnaire.land_owned_homestead or ''],
        ['Land owned (pond):', questionnaire.land_owned_pond or ''],
        ['Land owned (orchard):', questionnaire.land_owned_orchard or '']
    ]
    
    land_table = create_data_table(land_data)
    elements.append(land_table)
    elements.append(Spacer(1, 0.15*inch))
    
    elements.append(Paragraph("14. Cultivation Frequency", ParagraphStyle(
        'SubHeading',
        parent=styles['Normal'],
        fontSize=11,
        textColor=colors.HexColor('#003366'),
        spaceAfter=6,
        fontName='Helvetica-Bold'
    )))
    
    cultivation_data = [
        ['Cultivation frequency (times per year):', questionnaire.cultivation_frequency or '']
    ]
    
    cultivation_table = create_data_table(cultivation_data)
    elements.append(cultivation_table)
    elements.append(Spacer(1, 0.15*inch))
    
    elements.append(Paragraph("15. Farm Product Sufficiency", ParagraphStyle(
        'SubHeading',
        parent=styles['Normal'],
        fontSize=11,
        textColor=colors.HexColor('#003366'),
        spaceAfter=6,
        fontName='Helvetica-Bold'
    )))
    
    sufficiency_data = [
        ['Farm products sufficient for family?:', questionnaire.farm_product_sufficiency or '']
    ]
    
    sufficiency_table = create_data_table(sufficiency_data)
    elements.append(sufficiency_table)
    elements.append(Spacer(1, 0.15*inch))
    
    elements.append(Paragraph("16. Alternative Income Sources", ParagraphStyle(
        'SubHeading',
        parent=styles['Normal'],
        fontSize=11,
        textColor=colors.HexColor('#003366'),
        spaceAfter=6,
        fontName='Helvetica-Bold'
    )))
    
    alternative_data = [
        ['Alternative income sources:', questionnaire.alternative_income_sources or '']
    ]
    
    alternative_table = create_data_table(alternative_data)
    elements.append(alternative_table)
    elements.append(Spacer(1, 0.15*inch))
    
    elements.append(Paragraph("17. Borrowing Details", ParagraphStyle(
        'SubHeading',
        parent=styles['Normal'],
        fontSize=11,
        textColor=colors.HexColor('#003366'),
        spaceAfter=6,
        fontName='Helvetica-Bold'
    )))
    
    borrowing_data = [
        ['Borrowing details (sources, amount, interest):', questionnaire.borrowing_details or '']
    ]
    
    borrowing_table = create_data_table(borrowing_data)
    elements.append(borrowing_table)
    elements.append(Spacer(1, 0.2*inch))
    
    # HEALTH AND SANITATION
    elements.append(Paragraph("HEALTH AND SANITATION", heading_style))
    elements.append(Spacer(1, 0.1*inch))
    
    elements.append(Paragraph("Waste Disposal", ParagraphStyle(
        'SubHeading',
        parent=styles['Normal'],
        fontSize=11,
        textColor=colors.HexColor('#003366'),
        spaceAfter=6,
        fontName='Helvetica-Bold'
    )))
    
    health_data = [
        ['Waste disposal location:', questionnaire.waste_disposal_location or '']
    ]
    
    health_table = create_data_table(health_data)
    elements.append(health_table)
    elements.append(Spacer(1, 0.15*inch))
    
    elements.append(Paragraph("Cooking Fuel", ParagraphStyle(
        'SubHeading',
        parent=styles['Normal'],
        fontSize=11,
        textColor=colors.HexColor('#003366'),
        spaceAfter=6,
        fontName='Helvetica-Bold'
    )))
    
    fuel_data = [
        ['Cooking fuel type:', questionnaire.cooking_fuel_type or '']
    ]
    
    fuel_table = create_data_table(fuel_data)
    elements.append(fuel_table)
    elements.append(Spacer(1, 0.15*inch))
    
    elements.append(Paragraph("Health Care Facilities", ParagraphStyle(
        'SubHeading',
        parent=styles['Normal'],
        fontSize=11,
        textColor=colors.HexColor('#003366'),
        spaceAfter=6,
        fontName='Helvetica-Bold'
    )))
    
    healthcare_data = [
        ['Treatment facilities used:', questionnaire.health_care_destination or '']
    ]
    
    healthcare_table = create_data_table(healthcare_data)
    elements.append(healthcare_table)
    elements.append(Spacer(1, 0.15*inch))
    
    elements.append(Paragraph("Government Health Care Service Problems", ParagraphStyle(
        'SubHeading',
        parent=styles['Normal'],
        fontSize=11,
        textColor=colors.HexColor('#003366'),
        spaceAfter=6,
        fontName='Helvetica-Bold'
    )))
    
    problems_data = [
        ['Problems reported:', questionnaire.health_service_problems or '']
    ]
    
    problems_table = create_data_table(problems_data)
    elements.append(problems_table)
    
    # Build PDF
    doc.build(elements)
    
    # Get the value of the BytesIO buffer and return it
    pdf = buffer.getvalue()
    buffer.close()
    return pdf


def create_data_table(data):
    """Helper function to create formatted data tables with beautiful styling"""
    table = Table(data, colWidths=[2.5*inch, 4*inch])
    table.setStyle(TableStyle([
        # Label column (left) styling
        ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#e6f2ff')),
        ('TEXTCOLOR', (0, 0), (0, -1), colors.HexColor('#003366')),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (0, -1), 9),
        ('ALIGN', (0, 0), (0, -1), 'LEFT'),
        
        # Value column (right) styling
        ('BACKGROUND', (1, 0), (1, -1), colors.white),
        ('TEXTCOLOR', (1, 0), (1, -1), colors.black),
        ('FONTNAME', (1, 0), (1, -1), 'Helvetica'),
        ('FONTSIZE', (1, 0), (1, -1), 9),
        ('ALIGN', (1, 0), (1, -1), 'LEFT'),
        
        # Padding and spacing
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
        
        # Borders
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#cccccc')),
        ('BOX', (0, 0), (-1, -1), 1, colors.HexColor('#003366')),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ]))
    return table
