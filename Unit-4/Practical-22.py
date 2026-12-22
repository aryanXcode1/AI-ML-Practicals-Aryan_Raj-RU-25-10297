# Name       : Aryan Raj
# ERP ID     : RU-25-10297
# Unit       : Unit 4 Reasoning Under Uncertainty and Game Playing
# Practical  : 22
# Title      : Predict weather conditions using probabilistic/Bayesian reasoning based on observations
# Question   : Experiment 22: Write a Python program to implement a probabilistic model that predicts weather conditions based on humidity and temperature observations.

# (humidity, temperature, weather)
data = [("high", "hot", "rainy"), ("high", "mild", "rainy"), ("high", "cool", "rainy"),
        ("high", "hot", "cloudy"), ("high", "mild", "cloudy"), ("normal", "mild", "cloudy"),
        ("normal", "hot", "sunny"), ("normal", "hot", "sunny"), ("normal", "mild", "sunny"),
        ("low", "hot", "sunny")]

def predict(humidity, temp):
    scores = {}
    for label in {d[2] for d in data}:
        rows = [d for d in data if d[2] == label]
        p = len(rows) / len(data)
        p *= (sum(r[0] == humidity for r in rows) + 1) / (len(rows) + 3)   # Laplace smoothing
        p *= (sum(r[1] == temp for r in rows) + 1) / (len(rows) + 3)
        scores[label] = p
    total = sum(scores.values())
    return {k: v / total for k, v in scores.items()}

for h, t in [("high", "mild"), ("normal", "hot")]:
    probs = predict(h, t)
    print(f"Humidity={h}, Temperature={t}")
    for label, p in sorted(probs.items(), key=lambda x: -x[1]):
        print(f"  P({label}) = {p:.3f}")
    print("  Prediction:", max(probs, key=probs.get))
