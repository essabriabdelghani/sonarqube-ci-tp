def summarize_sales(values):
    result = {}
    result["count"] = len(values)
    result["total"] = sum(values)
    result["average"] = result["total"] / max(1, result["count"])
    result["minimum"] = min(values) if values else 0
    result["maximum"] = max(values) if values else 0
    result["range"] = result["maximum"] - result["minimum"]
    result["positive"] = len([v for v in values if v > 0])
    result["negative"] = len([v for v in values if v < 0])
    result["ratio"] = result["positive"] / max(1, result["count"])
    result["empty"] = result["count"] == 0
    result["span"] = result["range"] / max(1, result["count"])
    return result


def summarize_purchases(values):
    result = {}
    result["count"] = len(values)
    result["total"] = sum(values)
    result["average"] = result["total"] / max(1, result["count"])
    result["minimum"] = min(values) if values else 0
    result["maximum"] = max(values) if values else 0
    result["range"] = result["maximum"] - result["minimum"]
    result["positive"] = len([v for v in values if v > 0])
    result["negative"] = len([v for v in values if v < 0])
    result["ratio"] = result["positive"] / max(1, result["count"])
    result["empty"] = result["count"] == 0
    result["span"] = result["range"] / max(1, result["count"])
    return result