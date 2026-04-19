import ROOT
h=ROOT.TH1F("h", "Histogram",10,0,10)
for in range(10):
    h.Fill(i)
print("Entries =", h.GetEntries())
EOF