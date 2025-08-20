def nil_calculator(sport, position, instagram_followers, tiktok_followers, pinterest_followers, school):
    base_image_rate = {
        "instagram": (0.0012, 0.0021),  
        "tiktok": (0.0009, 0.0017),
        "pinterest": (0.0008, 0.0015)
    }
    base_video_rate = {
        "instagram": (0.0016, 0.0029),
        "tiktok": (0.0012, 0.0024),
        "pinterest": (0.0013, 0.0025)
    }
    
    # Sport multipliers (example values)
    sport_multiplier = {
        "football": 1.3,
        "basketball": 1.2,
        "soccer": 1.1,
        "other": 1.0
    }
    
    # Position multipliers (football example)
    position_multiplier = {
        "quarterback": 1.5,
        "wide receiver": 1.3,
        "lineman": 0.9,
        "other": 1.0
    }
    
    # School multipliers for NIL Career Value (placeholder)
    school_multiplier = {
        "Arizona State University": 1.05,
        "Brigham Young University": 1.0,
        "Baylor University": 1.03,
        "default": 1.0
    }
    
    # Followers dictionary
    followers = {
        "instagram": instagram_followers,
        "tiktok": tiktok_followers,
        "pinterest": pinterest_followers
    }
    
    # Calculate overall values
    overall_low = 0
    overall_high = 0
    for platform in followers:
        img_low, img_high = base_image_rate[platform]
        vid_low, vid_high = base_video_rate[platform]
        f_count = followers[platform]
        
        img_value_low = img_low * f_count
        img_value_high = img_high * f_count
        vid_value_low = vid_low * f_count
        vid_value_high = vid_high * f_count
        
        overall_low += img_value_low + vid_value_low
        overall_high += img_value_high + vid_value_high
    
    # Apply sport & position multipliers
    sport_mult = sport_multiplier.get(sport.lower(), 1.0)
    pos_mult = position_multiplier.get(position.lower(), 1.0)
    overall_low *= sport_mult * pos_mult
    overall_high *= sport_mult * pos_mult
    
    # NIL Career Value (simplified)
    school_mult = school_multiplier.get(school, school_multiplier["default"])
    nil_low = overall_low * 100 * school_mult
    nil_high = overall_high * 100 * school_mult
    
    return {
        "Overall Values": {
            "Low": round(overall_low, 2),
            "High": round(overall_high, 2)
        },
        "NIL Career Value": {
            "Low": round(nil_low, 2),
            "High": round(nil_high, 2)
        }
    }

# Example usage
result = nil_calculator(
    sport="football",
    position="quarterback",
    instagram_followers=50000,
    tiktok_followers=30000,
    pinterest_followers=10000,
    school="Arizona State University"
)

print(result)
