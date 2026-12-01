
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pathlib import Path

# Create presentation
prs = Presentation()

# File locations
base_path = Path(__file__).resolve().parent
chart_folder = base_path.parent / "Task-3-Five-Visualisations" / "output"
output_folder = base_path / "presentation"
output_folder.mkdir(exist_ok=True)

# Function to add title and content slide
def add_text_slide(title, content):
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = title

    text_box = slide.placeholders[1]
    text_box.text = content

    for paragraph in text_box.text_frame.paragraphs:
        paragraph.font.size = Pt(20)

    return slide


# Slide 1: Title
slide = prs.slides.add_slide(prs.slide_layouts[0])
slide.shapes.title.text = "Sales Performance Analysis"
slide.placeholders[1].text = "Data Analytics Project\nPython, Pandas and Matplotlib"


# Slide 2: Introduction
add_text_slide(
    "Project Introduction",
    "This project analyzes customer sales data to understand business performance.\n\n"
    "The analysis includes data cleaning, exploratory analysis and five visualizations."
)

# Slide 3: Project Objectives
add_text_slide(
    "Project Objectives",
    "- Clean and prepare sales data\n"
    "- Analyze sales performance\n"
    "- Compare product categories and regions\n"
    "- Identify monthly sales trends\n"
    "- Create meaningful visualizations"
)

# Slide 4: Tools Used
add_text_slide(
    "Tools and Technologies",
    "- Python\n"
    "- Pandas\n"
    "- Matplotlib\n"
    "- CSV Dataset\n"
    "- Visual Studio Code\n"
    "- GitHub"
)

# Function to add chart slides
def add_chart_slide(title, filename):
    slide = prs.slides.add_slide(prs.slide_layouts[5])
    slide.shapes.title.text = title

    image_path = chart_folder / filename

    if image_path.exists():
        slide.shapes.add_picture(
            str(image_path),
            Inches(1.5),
            Inches(1.4),
            width=Inches(7)
        )
    else:
        textbox = slide.shapes.add_textbox(
            Inches(1), Inches(3), Inches(8), Inches(1)
        )
        textbox.text_frame.text = f"Chart not found: {filename}"


# Slide 5 to 9: Five Visualizations
add_chart_slide("Category-wise Sales", "1_category_sales.png")
add_chart_slide("Region-wise Sales", "2_region_sales.png")
add_chart_slide("Monthly Sales Trend", "3_monthly_sales.png")
add_chart_slide("Product-wise Quantity Sold", "4_product_quantity.png")
add_chart_slide("Payment Mode Distribution", "5_payment_mode.png")

# Slide 10: Conclusion
add_text_slide(
    "Conclusion",
    "The project demonstrates how Python can be used for sales data analysis.\n\n"
    "The visualizations help understand sales patterns, product performance "
    "and regional distribution.\n\n"
    "The dataset used is sample data created for learning purposes."
)

# Save PowerPoint
file_path = output_folder / "Sales_Analysis_Presentation.pptx"
prs.save(file_path)

print("PowerPoint presentation created successfully!")
print("Saved at:", file_path)
