def generate_sop(process_name, steps):
    sop = f"# SOP: {process_name}\n\n"
    for i, step in enumerate(steps, 1):
        sop += f"{i}. {step}\n"
    return sop
