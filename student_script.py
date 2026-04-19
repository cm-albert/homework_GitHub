import ROOT
h=ROOT.TH1F("h", "Histogram",20,0,5)
for i in range(10):
    h.Fill(i)
print("Entries =", h.GetEntries())
EOF
