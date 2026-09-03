import os
from PIL import Image, ImageDraw, ImageFont

def get_font(size, bold=False):
    font_paths = [
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
        "C:/Windows/Fonts/calibrib.ttf" if bold else "C:/Windows/Fonts/calibri.ttf",
        "C:/Windows/Fonts/segoeuib.ttf" if bold else "C:/Windows/Fonts/segoeui.ttf",
    ]
    for p in font_paths:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                continue
    return ImageFont.load_default()

def create_a4_job_card(output_path, sample_data=None, width=1654, height=2338):
    """
    Creates an A4 portrait job card image (1654 x 2338 at ~200 DPI).
    If sample_data is provided, fills in the fields.
    """
    img = Image.new("RGB", (width, height), color=(255, 255, 255))
    draw = ImageDraw.Draw(img)

    # Margins & Bounds
    margin_x = 70
    margin_y = 60
    content_w = width - (margin_x * 2)

    # Outer border
    draw.rectangle(
        [margin_x, margin_y, width - margin_x, height - margin_y],
        outline=(30, 41, 59),
        width=3
    )

    # Header section
    header_h = 170
    draw.rectangle(
        [margin_x, margin_y, width - margin_x, margin_y + header_h],
        fill=(248, 250, 252),
        outline=(30, 41, 59),
        width=2
    )

    title_font = get_font(42, bold=True)
    sub_font = get_font(22, bold=False)
    bold_label_font = get_font(24, bold=True)
    regular_font = get_font(24, bold=False)
    section_font = get_font(24, bold=True)
    small_font = get_font(18, bold=False)

    # Title & Workshop Info
    draw.text((margin_x + 30, margin_y + 25), "SSMC AUTOMOTIVE SERVICE CENTER", fill=(15, 23, 42), font=title_font)
    draw.text((margin_x + 32, margin_y + 80), "Authorized Multi-Brand 2-Wheeler / 4-Wheeler Service & Repair", fill=(71, 85, 105), font=sub_font)
    draw.text((margin_x + 32, margin_y + 115), "Address: Main Road, Kathmandu | Contact: +977-9800000000 | Email: service@ssmc.com", fill=(100, 116, 139), font=small_font)

    # Badge on right side of header
    jc_box_w = 260
    jc_box_h = 100
    jc_box_x = width - margin_x - jc_box_w - 25
    jc_box_y = margin_y + 35
    draw.rectangle([jc_box_x, jc_box_y, jc_box_x + jc_box_w, jc_box_y + jc_box_h], fill=(241, 245, 249), outline=(148, 163, 184), width=2)
    draw.text((jc_box_x + 20, jc_box_y + 15), "JOB CARD", fill=(15, 23, 42), font=get_font(24, bold=True))
    jc_no = sample_data.get("job_card_no", "JC-2026-0892") if sample_data else "JC-_________"
    draw.text((jc_box_x + 20, jc_box_y + 55), f"No: {jc_no}", fill=(30, 41, 59), font=get_font(22, bold=True))

    curr_y = margin_y + header_h

    def draw_section_header(y, title):
        draw.rectangle([margin_x, y, width - margin_x, y + 42], fill=(226, 232, 240), outline=(30, 41, 59), width=1)
        draw.text((margin_x + 20, y + 8), title, fill=(15, 23, 42), font=section_font)
        return y + 42

    # 1. Customer Information Block
    curr_y = draw_section_header(curr_y, "1. CUSTOMER INFORMATION")
    cust_fields = [
        ("Customer Name:", "customer_name", 220),
        ("Customer Number:", "customer_number", 240),
        ("Customer Address:", "customer_address", 250),
    ]
    field_h = 52
    for lbl, key, offset in cust_fields:
        draw.rectangle([margin_x, curr_y, width - margin_x, curr_y + field_h], fill=(255, 255, 255), outline=(203, 213, 225), width=1)
        draw.text((margin_x + 20, curr_y + 13), lbl, fill=(15, 23, 42), font=bold_label_font)
        val_x = margin_x + offset + 15
        if sample_data and key in sample_data:
            draw.text((val_x, curr_y + 13), str(sample_data[key]), fill=(17, 24, 39), font=regular_font)
        else:
            draw.line([(val_x, curr_y + 38), (width - margin_x - 30, curr_y + 38)], fill=(203, 213, 225), width=1)
        curr_y += field_h

    # 2. Vehicle Information Block
    curr_y = draw_section_header(curr_y, "2. VEHICLE INFORMATION")
    veh_fields = [
        ("Vehicle Type:", "vehicle_type", 200),
        ("Vehicle Registration Number:", "vehicle_registration_number", 390),
        ("Vehicle Chassis Number:", "vehicle_chasis_number", 340),
    ]
    for lbl, key, offset in veh_fields:
        draw.rectangle([margin_x, curr_y, width - margin_x, curr_y + field_h], fill=(255, 255, 255), outline=(203, 213, 225), width=1)
        draw.text((margin_x + 20, curr_y + 13), lbl, fill=(15, 23, 42), font=bold_label_font)
        val_x = margin_x + offset + 15
        if sample_data and key in sample_data:
            draw.text((val_x, curr_y + 13), str(sample_data[key]), fill=(17, 24, 39), font=regular_font)
        else:
            draw.line([(val_x, curr_y + 38), (width - margin_x - 30, curr_y + 38)], fill=(203, 213, 225), width=1)
        curr_y += field_h

    # 3. Service & Check-In Details
    curr_y = draw_section_header(curr_y, "3. SERVICE & CHECK-IN INFORMATION")
    srv_fields = [
        ("Date Time:", "date_time", 180),
        ("Current Odometer Reading:", "current_odometer_reading", 370),
        ("Fuel Level:", "fuel_level", 180),
        ("Service Type:", "service_type", 200),
        ("Expected Delivery Date Time:", "expected_delivery_date_time", 380),
        ("Service Advisor:", "service_advisor", 230),
        ("Helmet Kept:", "helmet_kept", 190),
    ]
    for lbl, key, offset in srv_fields:
        draw.rectangle([margin_x, curr_y, width - margin_x, curr_y + field_h], fill=(255, 255, 255), outline=(203, 213, 225), width=1)
        draw.text((margin_x + 20, curr_y + 13), lbl, fill=(15, 23, 42), font=bold_label_font)
        val_x = margin_x + offset + 15
        if sample_data and key in sample_data:
            draw.text((val_x, curr_y + 13), str(sample_data[key]), fill=(17, 24, 39), font=regular_font)
        else:
            draw.line([(val_x, curr_y + 38), (width - margin_x - 30, curr_y + 38)], fill=(203, 213, 225), width=1)
        curr_y += field_h

    # 3. Customer Complaints / Description Section
    curr_y = draw_section_header(curr_y, "3. CUSTOMER COMPLAINTS / DESCRIPTION")

    # Table Header
    tbl_hdr_h = 42
    draw.rectangle([margin_x, curr_y, width - margin_x, curr_y + tbl_hdr_h], fill=(241, 245, 249), outline=(148, 163, 184), width=1)
    
    col_sno_w = 80
    col_act_w = 400
    col_desc_w = content_w - col_sno_w - col_act_w

    x_sno = margin_x
    x_desc = margin_x + col_sno_w
    x_act = x_desc + col_desc_w

    draw.text((x_sno + 15, curr_y + 10), "S.N.", fill=(15, 23, 42), font=get_font(20, bold=True))
    draw.text((x_desc + 20, curr_y + 10), "Reported Issues / Description of Work Required", fill=(15, 23, 42), font=get_font(20, bold=True))
    draw.text((x_act + 20, curr_y + 10), "Mechanic / Technical Action", fill=(15, 23, 42), font=get_font(20, bold=True))

    draw.line([(x_desc, curr_y), (x_desc, curr_y + tbl_hdr_h)], fill=(148, 163, 184), width=1)
    draw.line([(x_act, curr_y), (x_act, curr_y + tbl_hdr_h)], fill=(148, 163, 184), width=1)
    curr_y += tbl_hdr_h

    # Table rows
    table_row_h = 50
    num_complaint_rows = 4
    sample_complaints = sample_data.get("description", []) if sample_data else []

    for r_i in range(num_complaint_rows):
        ry = curr_y + (r_i * table_row_h)
        draw.rectangle([margin_x, ry, width - margin_x, ry + table_row_h], outline=(203, 213, 225), width=1)
        draw.line([(x_desc, ry), (x_desc, ry + table_row_h)], fill=(203, 213, 225), width=1)
        draw.line([(x_act, ry), (x_act, ry + table_row_h)], fill=(203, 213, 225), width=1)

        draw.text((x_sno + 20, ry + 13), f"{r_i + 1}.", fill=(100, 116, 139), font=regular_font)

        if r_i < len(sample_complaints):
            draw.text((x_desc + 20, ry + 13), sample_complaints[r_i], fill=(17, 24, 39), font=regular_font)

    curr_y += (num_complaint_rows * table_row_h)

    # 4. Remarks & Checklist / Signatures
    curr_y = draw_section_header(curr_y, "4. INSPECTION & AUTHORIZATION")

    rem_h = 130
    draw.rectangle([margin_x, curr_y, width - margin_x, curr_y + rem_h], outline=(148, 163, 184), width=1)
    draw.text((margin_x + 15, curr_y + 12), "Special Instructions / Remarks:", fill=(71, 85, 105), font=get_font(20, bold=True))
    if sample_data and "remarks" in sample_data:
        draw.text((margin_x + 15, curr_y + 45), sample_data["remarks"], fill=(17, 24, 39), font=regular_font)

    curr_y += rem_h

    # Signatures
    sig_h = height - margin_y - curr_y
    draw.rectangle([margin_x, curr_y, width - margin_x, height - margin_y], fill=(248, 250, 252), outline=(30, 41, 59), width=1)

    sig_y_line = curr_y + sig_h - 75
    # Customer Signature
    draw.line([(margin_x + 80, sig_y_line), (margin_x + 450, sig_y_line)], fill=(71, 85, 105), width=2)
    draw.text((margin_x + 130, sig_y_line + 15), "Customer Signature", fill=(30, 41, 59), font=bold_label_font)
    if sample_data:
        draw.text((margin_x + 150, sig_y_line - 35), str(sample_data.get("customer_name", "")), fill=(30, 41, 59), font=get_font(24, bold=True))

    # Service Advisor Signature
    draw.line([(width - margin_x - 450, sig_y_line), (width - margin_x - 80, sig_y_line)], fill=(71, 85, 105), width=2)
    draw.text((width - margin_x - 410, sig_y_line + 15), "Service Advisor Signature", fill=(30, 41, 59), font=bold_label_font)
    if sample_data:
        draw.text((width - margin_x - 380, sig_y_line - 35), str(sample_data.get("service_advisor", "")), fill=(30, 41, 59), font=get_font(24, bold=True))

    # Save
    img.save(output_path, quality=95)
    print(f"Saved: {output_path}")

if __name__ == "__main__":
    sample = {
        "job_card_no": "JC-2026-1049",
        "customer_name": "Rohan Shrestha",
        "customer_number": "9841234567",
        "customer_address": "Baneshwor, Kathmandu",
        "vehicle_type": "Motorcycle (Yamaha FZ-S)",
        "vehicle_registration_number": "BA 99 PA 4521",
        "vehicle_chasis_number": "ME4RG1238K9012345",
        "date_time": "2026-09-03 10:30 AM",
        "current_odometer_reading": "14850 km",
        "fuel_level": "3/4 Tank",
        "service_type": "Full Periodic Servicing",
        "expected_delivery_date_time": "2026-09-03 05:00 PM",
        "service_advisor": "Bikash Adhikari",
        "helmet_kept": "Yes (Vega Full Face)",
        "description": [
            "Engine oil and oil filter replacement",
            "Front disc brake squeaking sound during braking",
            "Chain slack adjustment and lubrication",
            "Carburetor / FI clean and idle speed tuning",
            "General wash, electrical horn and indicator check"
        ],
        "remarks": "Customer requested original Yamalube engine oil. Notify via SMS when ready."
    }

    base_dir = os.path.dirname(os.path.abspath(__file__))
    blank_path = os.path.join(base_dir, "job_card_a4_blank.png")
    filled_path = os.path.join(base_dir, "job_card_a4_sample.png")

    create_a4_job_card(blank_path, sample_data=None)
    create_a4_job_card(filled_path, sample_data=sample)
