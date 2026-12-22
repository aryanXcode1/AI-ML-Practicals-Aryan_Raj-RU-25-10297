# Name       : Aryan Raj
# ERP ID     : RU-25-10297
# Unit       : Unit 3 Knowledge Representation and Reasoning
# Practical  : 16
# Title      : Represent knowledge using a Semantic Network and infer new facts using Forward Chaining
# Question   : Experiment 16: Write a Python program to represent knowledge using a Semantic Network (as a graph/dictionary) and infer new facts using Forward Chaining.

net = {("Canary", "is_a", "Bird"), ("Bird", "is_a", "Animal"),
       ("Bird", "can", "fly"), ("Bird", "has", "wings"),
       ("Animal", "can", "breathe")}

def forward_chain(facts):
    facts = set(facts)
    while True:
        new = set()
        for a, r1, b in facts:
            if r1 != "is_a": continue
            for c, r2, d in facts:
                if c == b:                       # transitivity and inheritance
                    new.add((a, r2, d))
        if new <= facts: return facts
        for f in sorted(new - facts):
            print("Inferred:", *f)
        facts |= new

all_facts = forward_chain(net)
print("Can Canary breathe?", ("Canary", "can", "breathe") in all_facts)
