def qa_flags(geom, pixels, conf, min_px=30, min_conf=0.6):
    f = []
    if geom is None or geom.is_empty: f.append("empty")
    elif not geom.is_valid: f.append("invalid")
    if pixels < min_px: f.append("tiny")
    if conf < min_conf: f.append("low_confidence")
    return ",".join(f) or "ok"