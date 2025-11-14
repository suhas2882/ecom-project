from pptx import Presentation
from pptx.util import Inches
import os

prs = Presentation()

# Title slide
slide = prs.slides.add_slide(prs.slide_layouts[0])
title = slide.shapes.title
if title: title.text = "E-Commerce Project Results"
try:
    slide.placeholders[1].text = "Generated charts: Top Users and Top Products"
except Exception:
    pass

# Slide 1: Top Users chart
slide = prs.slides.add_slide(prs.slide_layouts[5])
try:
    slide.shapes.title.text = "Top Users by Spend"
except Exception:
    pass
if os.path.exists("top_users_chart.png"):
    slide.shapes.add_picture("top_users_chart.png", Inches(1), Inches(1.2), width=Inches(8))
else:
    tb = slide.shapes.add_textbox(Inches(1), Inches(1.5), Inches(8), Inches(1))
    tb.text = "top_users_chart.png not found"

# Slide 2: Top Products chart
slide = prs.slides.add_slide(prs.slide_layouts[5])
try:
    slide.shapes.title.text = "Top Products by Revenue"
except Exception:
    pass
if os.path.exists("top_products_chart.png"):
    slide.shapes.add_picture("top_products_chart.png", Inches(1), Inches(1.2), width=Inches(8))
else:
    tb = slide.shapes.add_textbox(Inches(1), Inches(1.5), Inches(8), Inches(1))
    tb.text = "top_products_chart.png not found"

prs.save("ecom_presentation.pptx")
print("Saved ecom_presentation.pptx")
