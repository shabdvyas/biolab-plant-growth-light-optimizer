CROPS={"Lettuce":(200,14),"Basil":(300,16),"Tomato seedling":(400,16),"Microgreens":(150,12),"Chilli":(450,16)}
def dli(ppfd,hours): return ppfd*hours*3600/1e6
def main():
    area=0.5; efficacy=2.5  # umol/J typical LED
    for crop,(ppfd,hours) in CROPS.items():
        watts=ppfd*area/efficacy; kwh=watts*hours*30/1000; cost=kwh*8
        print(f"{crop:16s} PPFD={ppfd} {hours}h DLI={dli(ppfd,hours):5.1f} mol/m2/day LED~{watts:.0f}W cost~Rs{cost:.0f}/month")
    print("Rule of thumb: leafy greens DLI 12-17, fruiting crops 20-30 mol/m2/day.")
if __name__=="__main__": main()
