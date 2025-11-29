def recommend_outfit(temp_f, rain="none"):

    lines = []
    lines.append(f"Based on a temperature of {temp_f:.1f} °F,")

    t = temp_f
    # We use a set {} to prevent duplicate items if logic overlaps
    base_items = set()

    if t < 30:
        base_items = {
            "thermal base layer (top and bottom)",
            "thick sweater or fleece",
            "heavy winter coat",
            "warm hat that covers your ears",
            "scarf",
            "thick socks and insulated boots",
        }
    
    elif 20 <= t < 32:
        base_items = {
            "long sleeve shirt or light thermal",
            "warm sweater or fleece",
            "winter coat",
            "hat and gloves if you get cold easily", 
            "warm socks and closed toed shoes",
        }
    
    elif 32 <= t < 45:
        base_items = {
            "long sleeve shirt",
            "medium weight jacket or warm hoodie",
            "long pants (jeans or joggers)",
            "closed toe shoes or sneakers",
        }
    
    elif 45 <= t < 60:
        base_items = {
            "t-shirt plus light jacket or hoodie",
            "long pants (jeans or joggers)",
            "sneakers or casual shoes",
        }
    
    elif 60 <= t < 75:
        base_items = {
            "t-shirt or long sleeve shirt",
            "optional light jacket or flannel",
            "jeans or shorts",
            "sneakers or casual shoes",
        }
    elif 75 <= t < 85:
        base_items = {
            "light t-shirt",
            "shorts or lightweight pants",
            "light socks and breathable sneakers or sandals",
        }
    
    else:
        base_items = {
            "very light t-shirt or tank top",
            "shorts",
            "very breathable shoes or sandals",
            "consider a cap/hat and sunglasses",
            "drink plenty of water",
        }

    # --- CRITICAL FIX ---
    # The code below is now un-indented (moved left).
    # It now lines up with 'if t < 30', not 'base_items ='.
    
    rain_items = []
    rain = (rain or "none").lower()
    
    if rain in ("light", "moderate", "heavy"):
        rain_items.append("waterproof rain jacket or poncho")
    
    if rain in ("moderate", "heavy"):
        rain_items.append("waterproof boots or shoes")
        rain_items.append("umbrella")
    else:
        # This handles 'light' rain or implicit logic
        if rain == "light":
             rain_items.append("umbrella (optional but recommended)")

    if rain in ("moderate", "heavy") and t < 45:
        rain_items.append("make sure your coat is both warm and water resistant")

    lines.append("\nSuggested outfit:")
    for item in base_items:
        lines.append(f"- {item}")

    if rain_items:
        lines.append("\nBecause of the rain, also consider:")
        for item in rain_items:
            lines.append(f"- {item}")

    return "\n".join(lines)

