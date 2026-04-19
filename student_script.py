import ROOT
h=ROOT.TH1F("h", "Histogram",5,0,20)
for i in range(10):
    h.Fill(i)
print("Entries =", h.GetEntries())
EOF
