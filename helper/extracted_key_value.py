import re
import difflib

def normalize(text):
    text = text.lower()
    text = re.sub(r'[^a-z0-9 ]', ' ', text)
    return " ".join(text.split())

FIELD_MAP = {
    "customer name": "customer_name",
    "customer address": "customer_address",
    "customer number": "customer_number",
    "vehicle type": "vehicle_type",
    "vehicle chassis number": "vehicle_chasis_number",
    "vehicle chasis number": "vehicle_chasis_number",
    "vehicle registration number": "vehicle_registration_number",
    "registration number": "vehicle_registration_number",
    "reg no": "vehicle_registration_number",
    "date time": "date_time",
    "date": "date_time",
    "current odometer reading": "current_odometer_reading",
    "odometer": "current_odometer_reading",
    "km": "current_odometer_reading",
    "fuel level": "fuel_level",
    "service type": "service_type",
    "expected delivery date time": "expected_delivery_date_time",
    "expected delivery": "expected_delivery_date_time",
    "service advisor": "service_advisor",
    "helmet kept": "helmet_kept",
}

def parse_ocr_result(extracted_text):
    lines = [line.strip() for line in extracted_text if line.strip()]
    data = {value: "" for value in set(FIELD_MAP.values())}
    data["description"] = []

    desc_started = False
    
    for i, line in enumerate(lines):
        normalized_line = normalize(line)
        
        # Check for description
        if "description" in normalized_line or "complaint" in normalized_line:
            desc_started = True
            parts = re.split(r'[:\-\.]', line, 1)
            if len(parts) > 1:
                val = parts[1].strip()
                if val:
                    data["description"].append(val)
            continue
            
        if desc_started:
            # If it looks like a new field, stop description
            is_new_field = False
            for field in FIELD_MAP.keys():
                if difflib.SequenceMatcher(None, normalized_line[:len(field)], field).ratio() > 0.8:
                    is_new_field = True
                    desc_started = False
                    break
            
            if not is_new_field:
                clean_line = re.sub(r'^\d+\.?\s*', '', line).strip()
                if clean_line:
                    data["description"].append(clean_line)
                continue

        # Try to match fields
        best_match = None
        best_ratio = 0
        best_key = None
        val_part = ""
        
        # Split on common separators
        parts = re.split(r'[:\-\.]', line, 1)
        
        if len(parts) > 1:
            key_part = parts[0].strip()
            val_part = parts[1].strip()
        else:
            key_part = line.strip()
            
        norm_key = normalize(key_part)
        
        # If no separator was found, the key_part might contain both key and value
        # Let's check if the line STARTS with a known field
        if not val_part:
            for field, json_key in FIELD_MAP.items():
                if normalized_line.startswith(field):
                    best_key = json_key
                    # The value is everything after the field
                    # Find the actual split point in the original line
                    # by word count approximation
                    words_in_field = len(field.split())
                    val_part = " ".join(line.split()[words_in_field:])
                    best_ratio = 1.0
                    break
                    
        # If still no best_key, try fuzzy matching the key_part
        if not best_key:
            for field, json_key in FIELD_MAP.items():
                ratio = difflib.SequenceMatcher(None, norm_key, field).ratio()
                if ratio > 0.8 and ratio > best_ratio:
                    best_ratio = ratio
                    best_match = field
                    best_key = json_key
                
        if best_key:
            if val_part:
                data[best_key] = val_part
            elif i + 1 < len(lines):
                # If no value on same line, grab next line if it's not a key
                next_line = lines[i + 1].strip()
                next_norm = normalize(next_line.split(":", 1)[0])
                
                is_next_key = False
                for field in FIELD_MAP.keys():
                    if difflib.SequenceMatcher(None, next_norm, field).ratio() > 0.8:
                        is_next_key = True
                        break
                        
                if not is_next_key:
                    data[best_key] = next_line
                    
    # Fallback regex heuristics for common fields if empty
    joined_text = "\n".join(lines)
    
    if not data["customer_number"]:
        phones = re.findall(r'\b\d{10}\b', joined_text)
        if phones:
            data["customer_number"] = phones[0]
            
    if not data["vehicle_registration_number"]:
        regs = re.findall(r'\b[A-Z]{2,3}\s*\d{1,2}\s*[A-Z]{1,2}\s*\d{4}\b', joined_text.upper())
        if regs:
            data["vehicle_registration_number"] = regs[0]
            
    return data