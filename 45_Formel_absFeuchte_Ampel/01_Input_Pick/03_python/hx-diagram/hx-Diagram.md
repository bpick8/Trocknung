Um die Fläche unter der Kurve als Heatmap (von 0 = Grün am Ursprung (0,0) bis 1 = Rot direkt auf der Kurve) darzustellen, nutzen wir die implizite Gleichung der Lamé-Kurve als Maß für die relative Nähe zur Kurve:

\(z(x,y)=\left(\left(\frac{x}{a}\right)^{p}+\left(\frac{y}{m\cdot b}\right)^{p}\right)^{\frac{1}{p}}\)

• Am Ursprung (0,0) ergibt das genau 0 (Grün).
• Auf der Kurve selbst ergibt das genau 1 (Rot).
• Alles außerhalb (z > 1) wird ausgeblendet, sodass die Heatmap exakt unter der Kurve abschließt.
Für den Farbverlauf von Grün nach Rot eignet sich die Colormap RdYlGn_r (umgekehrtes Rot-Gelb-Grün: 0 = Grün, 0.5 = Gelb, 1 = Rot) perfekt.