"""Eq. (13) of Mayhew et al. (CoNLL 2019), set in HTML; shared by the research page and the landing page."""

# Eq. (13) of Mayhew, Chaturvedi, Tsai and Roth (CoNLL 2019): the BiLSTM-CRF loss of a dataset D of sentences s.
# Set in HTML: letters in EB Garamond, the script L and the summation sign in Libertinus Math.
EQ = """<div class="eq" role="math" aria-label="L equals minus the sum over s in D of log P sub theta of y superscript s given x superscript s">
<span class="m L">&#x2112;</span><span class="rel">=</span><span class="minus">&minus;</span><span class="sum"><span class="m sig">&#x2211;</span><span class="lim"><i>s</i><span class="m">&#x2208;</span><i>D</i></span></span>
<span class="op">log</span><i>P</i><sub><i>&theta;</i></sub><span class="p">(</span><b>y</b><sup>(<i>s</i>)</sup><span class="bar">|</span><b>x</b><sup>(<i>s</i>)</sup><span class="p">)</span>
</div>"""
EQ_CREDIT = ("The BiLSTM-CRF loss over a dataset <i>D</i> of sentences <i>s</i>, Eq. (13) of S. Mayhew, S. Chaturvedi, C.-T. Tsai and D. Roth, "
             "&ldquo;Named Entity Recognition with Partially Annotated Training Data,&rdquo; CoNLL 2019.")

# Size is set by the page: .eq{font-size:...}
EQ_CSS = """
.eq{font-size:clamp(24px,3.4vw,48px);text-align:center;line-height:1;white-space:nowrap;padding-bottom:.5em}
.eq i{font-style:italic} .eq b{font-weight:700} .eq .m{font-family:"Libertinus Math",serif;font-style:normal}
.eq .L{font-size:1.08em} .eq .rel{margin:0 .28em} .eq .minus{margin-right:.08em}
.eq .sum{display:inline-flex;flex-direction:column;align-items:center;margin:0 .12em 0 .05em;vertical-align:-.2em}
.eq .sig{font-size:1.7em;line-height:1} .eq .lim{font-size:.5em;margin-top:.1em}
.eq .op{margin-right:.22em} .eq .p{margin:0 .04em} .eq .bar{margin:0 .1em}
.eq sup{font-size:.58em;vertical-align:.62em;line-height:0;margin-left:.03em} .eq sub{font-size:.6em;vertical-align:-.32em;line-height:0;margin-left:.02em}
"""
