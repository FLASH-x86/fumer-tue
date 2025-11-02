#!/usr/bin/env python3
"""
Script to create a PowerPoint presentation about smoking
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor

def create_title_slide(prs, title, subtitle):
    """Create a title slide"""
    slide_layout = prs.slide_layouts[0]
    slide = prs.slides.add_slide(slide_layout)
    
    title_shape = slide.shapes.title
    subtitle_shape = slide.placeholders[1]
    
    title_shape.text = title
    subtitle_shape.text = subtitle
    
    return slide

def create_content_slide(prs, title, content_points):
    """Create a content slide with bullet points"""
    slide_layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(slide_layout)
    
    title_shape = slide.shapes.title
    title_shape.text = title
    
    body_shape = slide.placeholders[1]
    text_frame = body_shape.text_frame
    text_frame.clear()
    
    for point in content_points:
        p = text_frame.add_paragraph()
        p.text = point
        p.level = 0
        p.space_before = Pt(6)
    
    return slide

def main():
    # Create presentation
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)
    
    # Slide 1: Title
    create_title_slide(
        prs,
        "The Truth About Smoking",
        "Understanding the Risks and Finding a Path to Quit"
    )
    
    # Slide 2: What is Smoking?
    create_content_slide(
        prs,
        "What is Smoking?",
        [
            "Smoking involves inhaling tobacco smoke from cigarettes, cigars, or pipes",
            "Tobacco contains nicotine - a highly addictive substance",
            "Cigarettes contain over 7,000 chemicals",
            "At least 70 of these chemicals are known to cause cancer",
            "Smoking is one of the leading preventable causes of death worldwide"
        ]
    )
    
    # Slide 3: Health Risks
    create_content_slide(
        prs,
        "Major Health Risks",
        [
            "Lung Cancer: 90% of lung cancer deaths are caused by smoking",
            "Heart Disease: Increases risk of heart attack and stroke",
            "Respiratory Diseases: COPD, emphysema, chronic bronchitis",
            "Other Cancers: Throat, mouth, esophagus, bladder, kidney, pancreas",
            "Weakened Immune System: Increased susceptibility to infections",
            "Premature Aging: Wrinkles, yellowed teeth, damaged skin"
        ]
    )
    
    # Slide 4: Shocking Statistics
    create_content_slide(
        prs,
        "Smoking Statistics",
        [
            "8 million deaths per year worldwide due to tobacco use",
            "1.2 million deaths from secondhand smoke exposure",
            "Smokers die on average 10 years earlier than non-smokers",
            "Smoking costs over $300 billion annually in healthcare and lost productivity",
            "90% of smokers start before age 18",
            "Every day, about 1,600 youth smoke their first cigarette"
        ]
    )
    
    # Slide 5: Effects on the Body
    create_content_slide(
        prs,
        "How Smoking Affects Your Body",
        [
            "Brain: Addiction, increased stroke risk, altered brain chemistry",
            "Eyes: Cataracts, macular degeneration, vision loss",
            "Mouth & Throat: Bad breath, gum disease, tooth loss, cancer",
            "Lungs: Reduced capacity, chronic cough, cancer, COPD",
            "Heart: Increased heart rate, high blood pressure, heart disease",
            "Reproductive System: Reduced fertility, pregnancy complications"
        ]
    )
    
    # Slide 6: Secondhand Smoke
    create_content_slide(
        prs,
        "Dangers of Secondhand Smoke",
        [
            "Contains the same harmful chemicals as direct smoking",
            "No safe level of exposure to secondhand smoke",
            "Causes 41,000 deaths among non-smoking adults annually",
            "Children exposed have increased risk of SIDS, asthma, ear infections",
            "Increases heart disease risk by 25-30% in non-smokers",
            "Can linger in air for hours after smoking stops"
        ]
    )
    
    # Slide 7: Economic Impact
    create_content_slide(
        prs,
        "The Economic Burden",
        [
            "Average smoker spends $2,000-$5,000 per year on cigarettes",
            "Higher health insurance premiums for smokers",
            "Increased medical costs throughout lifetime",
            "Lost productivity due to smoking breaks and illness",
            "Reduced home resale value for homes where smoking occurred",
            "Higher life insurance rates for smokers"
        ]
    )
    
    # Slide 8: Benefits of Quitting
    create_content_slide(
        prs,
        "Benefits of Quitting Smoking",
        [
            "20 minutes: Heart rate and blood pressure drop",
            "12 hours: Carbon monoxide level in blood returns to normal",
            "2-12 weeks: Circulation improves, lung function increases",
            "1-9 months: Coughing and shortness of breath decrease",
            "1 year: Heart disease risk is cut in half",
            "5-15 years: Stroke risk reduced to that of a non-smoker",
            "10 years: Lung cancer death rate about half that of a smoker"
        ]
    )
    
    # Slide 9: How to Quit
    create_content_slide(
        prs,
        "Strategies for Quitting",
        [
            "Set a quit date and stick to it",
            "Identify your triggers and avoid them",
            "Use nicotine replacement therapy (patches, gum, lozenges)",
            "Consider prescription medications (Chantix, Zyban)",
            "Seek support from friends, family, or support groups",
            "Try behavioral therapy or counseling",
            "Stay active and exercise regularly",
            "Keep your hands and mouth busy with healthy alternatives"
        ]
    )
    
    # Slide 10: Resources for Help
    create_content_slide(
        prs,
        "Resources to Help You Quit",
        [
            "National Quitline: 1-800-QUIT-NOW (1-800-784-8669)",
            "Smokefree.gov - Free resources and support",
            "American Lung Association - Freedom From Smoking program",
            "American Cancer Society - Quit For Life program",
            "Mobile apps: QuitGuide, Smoke Free, Quit Genius",
            "Talk to your doctor about prescription options",
            "Join local support groups or online communities"
        ]
    )
    
    # Slide 11: Myths vs Facts
    create_content_slide(
        prs,
        "Common Myths About Smoking",
        [
            "MYTH: Light/low-tar cigarettes are safer → FACT: No cigarette is safe",
            "MYTH: Smoking helps you relax → FACT: Nicotine is a stimulant",
            "MYTH: Damage is already done → FACT: Quitting helps at any age",
            "MYTH: E-cigarettes are safe → FACT: Still contain harmful chemicals",
            "MYTH: I can quit anytime → FACT: Nicotine is highly addictive",
            "MYTH: Only heavy smokers get sick → FACT: Any smoking is harmful"
        ]
    )
    
    # Slide 12: Conclusion
    create_content_slide(
        prs,
        "Take Action Today",
        [
            "Smoking is the leading preventable cause of death",
            "It's never too late to quit - your body begins healing immediately",
            "Quitting improves health, saves money, and extends life",
            "Support and resources are available to help you succeed",
            "Make the decision to quit today for yourself and your loved ones",
            "Every cigarette you don't smoke is doing your body good"
        ]
    )
    
    # Slide 13: Thank You
    slide_layout = prs.slide_layouts[0]
    slide = prs.slides.add_slide(slide_layout)
    title_shape = slide.shapes.title
    subtitle_shape = slide.placeholders[1]
    title_shape.text = "Thank You"
    subtitle_shape.text = "Choose Health. Choose Life. Quit Smoking Today."
    
    # Save presentation
    filename = "Smoking_Presentation.pptx"
    prs.save(filename)
    print(f"✓ Presentation created successfully: {filename}")
    print(f"✓ Total slides: {len(prs.slides)}")
    print(f"✓ File saved to: /vercel/sandbox/{filename}")

if __name__ == "__main__":
    main()
