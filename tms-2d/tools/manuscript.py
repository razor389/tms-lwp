#!/usr/bin/env python3
"""Check the two-dimensional draft or build the review copy and offline reader."""
from __future__ import annotations

import argparse
from hashlib import sha256
from html import escape
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
TEX = ROOT / "tex"
REVIEW = ROOT / "review"
NAME = "D70"
# Reuse notation, structural checks and font embedding. Keep all writes here.
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT.parent / "tools"))
import check_manuscript as paper

check = paper.check
STYLE = paper.STYLE.replace("LOCAL WELL-POSEDNESS IN GRAPH COORDINATES",
                            "THE CAUCHY PROBLEM IN GRAPH COORDINATES").replace(
    "THE SCALAR TIMELIKE MINIMAL GRAPH EQUATION", "TIMELIKE MINIMAL GRAPHS IN TWO SPACE DIMENSIONS") + """
nav a.minor{font-size:.95em;padding-left:1.45em}
nav a.minor b{width:3.15em}
nav a.major{margin-top:.24em}
nav a:hover,nav a:focus-visible{color:#254864}
h2,h3,.stmt,.eq{scroll-margin-top:1em}
nav .more{display:none}
@page front{margin:.32in .52in .30in}
@media print{
  header,main>.abstract,nav{page:front}
  header{margin:.35em 0 .35em}
  h1{margin-bottom:.48em}
  .abstract{margin:.22em .92em}
  nav{margin:.55em 0 0;font-size:6.84pt;line-height:.79}
  nav .columns{column-count:2;column-gap:1.28em}
  nav .chapter{margin-bottom:0}
  nav .more{display:block;break-before:page}
  nav h3{margin:.08em 0 .32em}
  nav a{display:grid;grid-template-columns:2.5em 1fr 1.7em;break-inside:avoid}
  nav a.minor{grid-template-columns:3em 1fr 1.7em;padding-left:.4em}
  nav a b,nav a.minor b{grid-area:1/1;width:auto}
  nav a span{grid-area:1/3;text-align:right}
  nav b{padding-right:.32em}
  nav a.major{break-after:avoid;margin-top:.065em}
  h2,h3{break-after:avoid}
  .eq{break-before:avoid}
  .stmt{break-inside:avoid}
  h2[id="sec:intro"],h2[id="sec:fixed"],h2[id="sec:coarse"],h2[id="sec:error"],
  h2[id="sec:frame"],h2[id="sec:immersionchord"],
  h2[id="sec:formaverage"],h2[id="sec:frozen"],
  h2[id="sec:recovery"],h2[id="sec:projection"],h2[id="sec:scalartrace"],
  h2[id="sec:oneforms"],h3[id="sec:formcount"],
  h3[id="sec:formparameter"],h3[id="sec:formabsorb"],
  h2[id="sec:exactwaves"],h3[id="sec:exactconstruction"],h3[id="sec:exactwindow"],
  h3[id="sec:exactsector"],h3[id="sec:exactsum"],h3[id="sec:exactlevels"],
  h2[id="sec:reconstruction"],h3[id="sec:reconincrements"],h3[id="sec:reconcomm"],
  h3[id="sec:reconenergy"],h3[id="sec:reconrealize"],h3[id="sec:recontilt"],
  h3[id="sec:reconsharp"],h3[id="sec:reconslots"],h3[id="sec:reconinverse"],
  h2[id="sec:src"],h3[id="sec:srcslots"],h3[id="sec:srcsplit"],
  h3[id="sec:srcreg"],h3[id="sec:srcrow"],h3[id="sec:srcsingle"],
  h3[id="sec:srctest"],h3[id="sec:srcdata"],h3[id="sec:srcjet"],
  h3[id="sec:srcdiv"],h3[id="sec:srcscale"],
  h2[id="sec:translations"],h3[id="sec:trsum"],h3[id="sec:trrows"],
  h3[id="sec:trretained"],h3[id="sec:trchange"],h3[id="sec:trslice"],
  h3[id="sec:trends"],h3[id="sec:trmoving"],h3[id="sec:trtest"],
  h3[id="sec:trfree"],h3[id="sec:trcubic"],h3[id="sec:trlower"],
  h3[id="sec:traverage"],
  h2[id="sec:thin"],h3[id="sec:thinwindow"],h3[id="sec:thinends"],
  h3[id="sec:thinmeans"],h3[id="sec:thincover"],h3[id="sec:thinvolume"],
  h3[id="sec:thinmasses"],h3[id="sec:thinnecessary"],h3[id="sec:thinnullrow"],
  h3[id="sec:thinscale"],h3[id="sec:thinderivative"],h3[id="sec:thinmasslower"],
  h3[id="sec:thinmany"],h3[id="sec:thinmeanfail"],h3[id="sec:thinaverage"],
  h2[id="sec:masses"],h3[id="sec:masscolumn"],h3[id="sec:massdefect"],
  h3[id="sec:masscutoffs"],h3[id="sec:massretained"],h3[id="sec:masshigh"],
  h3[id="sec:masslinear"],h3[id="sec:masssum"],h3[id="sec:massslice"],
  h3[id="sec:masssobolev"],h3[id="sec:massleading"],h3[id="sec:masscarrier"],
  h3[id="sec:masspowers"],h3[id="sec:massradii"],h3[id="sec:massstanding"],
  h3[id="sec:massnext"],
  h2[id="sec:thincomm"],h3[id="sec:tckernel"],h3[id="sec:tctest"],
  h3[id="sec:tcproj"],h3[id="sec:tcinc"],h3[id="sec:tctime"],
  h3[id="sec:tcsum"],h3[id="sec:tcordered"],h3[id="sec:tcabsolute"],
  h3[id="sec:tcpatch"],h3[id="sec:tcsigned"],h3[id="sec:tcflat"],
  h3[id="sec:tcmoment"],h3[id="sec:tclower"],h3[id="sec:tcnext"],
  h2[id="sec:thinforms"],h3[id="sec:tfidentity"],h3[id="sec:tfsum"],
  h3[id="sec:tfenergy"],h3[id="sec:tfhigh"],h3[id="sec:tfintegral"],
  h3[id="sec:tfcurrent"],h3[id="sec:tfspatial"],h3[id="sec:tfdifferential"],
  h3[id="sec:tfexterior"],h3[id="sec:tfdivergence"],h3[id="sec:tftest"],
  h3[id="sec:tfflat"],h3[id="sec:tflimit"],h3[id="sec:tfentries"],
  h3[id="sec:tfstress"],h3[id="sec:tfsharp"],h3[id="sec:tfnext"],
  h2[id="sec:facecomparison"],h3[id="sec:fcnorms"],h3[id="sec:fctest"],
  h3[id="sec:fcresidual"],h3[id="sec:fcrows"],h3[id="sec:fcmass"],
  h3[id="sec:fcspatial"],h3[id="sec:fctime"],h3[id="sec:fcmoment"],
  h3[id="sec:fccorrection"],h3[id="sec:fcflat"],h3[id="sec:fcstress"],
  h3[id="sec:fctests"],h3[id="sec:fcpure"],h3[id="sec:fcsharp"],
  h3[id="sec:fcvariation"],h3[id="sec:fcquadratic"],h3[id="sec:fcharmonics"],
  h3[id="sec:fcmeans"],h3[id="sec:fchorizontal"],h3[id="sec:fccubic"],
  h3[id="sec:fcfourth"],h3[id="sec:fcmasssharp"],h3[id="sec:fcnext"],
  h2[id="sec:propagation"],h3[id="sec:prhalves"],h3[id="sec:prthickness"],
  h3[id="sec:prsum"],h3[id="sec:prrecon"],h3[id="sec:prpieces"],
  h3[id="sec:prosc"],h3[id="sec:prmodes"],h3[id="sec:prfixed"],
  h3[id="sec:prequations"],h3[id="sec:prtail"],h3[id="sec:prcomm"],
  h3[id="sec:prcurrent"],h3[id="sec:prsobolev"],h3[id="sec:prleading"],
  h3[id="sec:prsize"],h3[id="sec:prjets"],h3[id="sec:prprojecttest"],
  h3[id="sec:prnext"],
  h2[id="sec:codazzigrid"],h3[id="sec:cgcost"],h3[id="sec:cgspatial"],
  h3[id="sec:cgvariation"],h3[id="sec:cgfixed"],h3[id="sec:cgsystem"],
  h3[id="sec:cgfreeze"],h3[id="sec:cgchord"],h3[id="sec:cgmatrix"],
  h3[id="sec:cginverse"],h3[id="sec:cgreconstruct"],h3[id="sec:cgimprove"],
  h3[id="sec:cgdisk"],h3[id="sec:cgparameter"],h3[id="sec:cgsharp"],
  h3[id="sec:cgsectors"],h3[id="sec:cgray"],h3[id="sec:cgseries"],
  h3[id="sec:cgexample"],h3[id="sec:cgsize"],h3[id="sec:cglevels"],
  h3[id="sec:cgnext"],
  h2[id="sec:initialbounds"],h3[id="sec:ibsequence"],h3[id="sec:ibcount"],
  h3[id="sec:ibmass"],h3[id="sec:ibclose"],h3[id="sec:ibobserve"],
  h3[id="sec:ibgrowth"],h3[id="sec:iblevels"],h3[id="sec:ibabsolute"],
  h3[id="sec:ibsharp"],h3[id="sec:iblowlog"],h3[id="sec:ibmodel"],
  h3[id="sec:ibbudget"],h3[id="sec:ibnext"],
  h2[id="sec:smoothgraphs"],h3[id="sec:sgsystem"],h3[id="sec:sgenergy"],
  h3[id="sec:sgouter"],h3[id="sec:sgproducts"],h3[id="sec:sglocal"],
  h3[id="sec:sgconstraint"],h3[id="sec:sgcompare"],h3[id="sec:sgrate"],
  h3[id="sec:sglimit"],h3[id="sec:sgrestart"],h3[id="sec:sgheight"],
  h3[id="sec:sgglobal"],h3[id="sec:sgtail"],h3[id="sec:sgsum"],
  h3[id="sec:sgzero"],h3[id="sec:sgblock"],h3[id="sec:sgfinish"],
  h3[id="sec:sgtests"],h3[id="sec:sgtailtests"],h3[id="sec:sgtilt"],
  h3[id="sec:sgcopies"],h3[id="sec:sgcubic"],h3[id="sec:sgsign"],
  h3[id="sec:sgnext"],
  h2[id="sec:higher"],h3[id="sec:hecomm"],h3[id="sec:hetrace"],
  h3[id="sec:hejet"],h3[id="sec:heforms"],h3[id="sec:heorders"],
  h3[id="sec:heproduct"],h3[id="sec:hepowers"],h3[id="sec:helower"],
  h3[id="sec:henormal"],h3[id="sec:heray"],h3[id="sec:hevanish"],
  h3[id="sec:herecovery"],h3[id="sec:hecurrent"],h3[id="sec:hevariation"],
  h3[id="sec:heconsequence"],h3[id="sec:hetest"],h3[id="sec:heslots"],
  h3[id="sec:helowerexample"],h3[id="sec:herowtest"],h3[id="sec:herowsharp"],
  h3[id="sec:henext"],
  h2[id="sec:scalarwaves"],h3[id="sec:swtrace"],h3[id="sec:swform"],
  h3[id="sec:swends"],h3[id="sec:swdyad"],h3[id="sec:swdiv"],
  h3[id="sec:swbound"],h3[id="sec:swobserve"],h3[id="sec:swcomm"],
  h3[id="sec:swchoice"],h3[id="sec:swcompare"],h3[id="sec:swavg"],
  h3[id="sec:swode"],h3[id="sec:swtest"],h3[id="sec:swidentity"],
  h3[id="sec:swsum"],h3[id="sec:swmeasure"],h3[id="sec:swpacket"],
  h3[id="sec:swpulse"],h3[id="sec:swtests"],h3[id="sec:swnext"],
  h2[id="sec:separate"],h3[id="sec:solorentz"],h3[id="sec:socut"],
  h3[id="sec:socurrent"],h3[id="sec:sowindow"],h3[id="sec:sopulses"],
  h3[id="sec:somatrix"],h3[id="sec:soX"],h3[id="sec:sogram"],
  h3[id="sec:soforms"],h3[id="sec:soweighted"],h3[id="sec:soorder"],
  h3[id="sec:soray"],h3[id="sec:sogauss"],h3[id="sec:soblock"],
  h3[id="sec:soswitch"],h3[id="sec:sotransfer"],h3[id="sec:sofree"],
  h3[id="sec:soranks"],h3[id="sec:soclip"],h3[id="sec:soanchor"],
  h3[id="sec:sosingle"],h3[id="sec:sosplit"],h3[id="sec:sosum"],
  h3[id="sec:sopack"],h3[id="sec:sosector"],h3[id="sec:socost"],
  h3[id="sec:solevels"],h3[id="sec:sosparse"],h3[id="sec:soextent"],
  h3[id="sec:sonext"],
  h2[id="sec:canonical"],h3[id="sec:cprows"],h3[id="sec:cpone"],
  h3[id="sec:cpdual"],h3[id="sec:cpinterpolate"],h3[id="sec:cpvelocity"],
  h3[id="sec:cpcomplete"],h3[id="sec:cptrace"],h3[id="sec:cpaverage"],
  h3[id="sec:cpidentify"],h3[id="sec:cpspaces"],h3[id="sec:cpblock"],
  h3[id="sec:cpcut"],h3[id="sec:cpsubset"],h3[id="sec:cpinput"],
  h3[id="sec:cpholder"],h3[id="sec:cptime"],h3[id="sec:cpsquare"],
  h3[id="sec:cpsum"],h3[id="sec:cplower"],h3[id="sec:cprange"],
  h3[id="sec:cpflat"],h3[id="sec:cpfixed"],h3[id="sec:cpnext"],
  h2[id="sec:retarded"],h3[id="sec:rtfamily"],h3[id="sec:rtvariation"],
  h3[id="sec:rtdivide"],h3[id="sec:rtmoving"],h3[id="sec:rtsums"],
  h3[id="sec:rtmixed"],h3[id="sec:rtweak"],h3[id="sec:rtstate"],
  h3[id="sec:rtimprove"],h3[id="sec:rtend"],h3[id="sec:rtscaled"],h3[id="sec:rtdiv"],
  h3[id="sec:rtsharp"],h3[id="sec:rtdiagonal"],h3[id="sec:rtnext"],
  h2[id="sec:jacobi"],h3[id="sec:jcurrent"],h3[id="sec:jsign"],
  h3[id="sec:jtilt"],h3[id="sec:jmomenta"],h3[id="sec:jtraces"],
  h3[id="sec:jform"],h3[id="sec:jsource"],h3[id="sec:jpairs"],
  h3[id="sec:jabsolute"],h3[id="sec:jconstruct"],h3[id="sec:jpropagate"],
  h3[id="sec:jcomplete"],h3[id="sec:junique"],h3[id="sec:jscaled"],
  h3[id="sec:jcross"],h3[id="sec:jexpand"],h3[id="sec:jrescale"],
  h3[id="sec:jsharp"],h3[id="sec:jnext"],
  h2[id="sec:segment"],h3[id="sec:segpath"],h3[id="sec:segaverage"],
  h3[id="sec:segenergy"],h3[id="sec:segremainder"],h3[id="sec:segintegral"],
  h3[id="sec:segmixed"],h3[id="sec:segblocks"],h3[id="sec:segsource"],
  h3[id="sec:segmaps"],h3[id="sec:segfourth"],h3[id="sec:segsum"],
  h3[id="sec:segrestart"],h3[id="sec:seglower"],h3[id="sec:segsets"],
  h3[id="sec:segnext"],
  h2[id="sec:potential"],h3[id="sec:ptband"],h3[id="sec:ptmoving"],
  h3[id="sec:ptpulse"],h3[id="sec:ptforms"],h3[id="sec:ptcoeff"],
  h3[id="sec:ptfour"],h3[id="sec:ptchoice"],h3[id="sec:ptsum"],
  h3[id="sec:ptweighted"],h3[id="sec:pttriangle"],h3[id="sec:ptmodel"],
  h3[id="sec:ptrestart"],h3[id="sec:ptenergy"],h3[id="sec:ptlog"],
  h3[id="sec:ptdual"],h3[id="sec:ptlow"],h3[id="sec:pthigh"],
  h3[id="sec:ptmean"],h3[id="sec:ptlower"],h3[id="sec:ptmatch"],
  h3[id="sec:ptmatchtest"],h3[id="sec:ptheight"],h3[id="sec:ptheightzero"],
  h3[id="sec:ptplateau"],h3[id="sec:ptdetect"],h3[id="sec:ptnext"],
  h2[id="sec:ordinaryorders"],h3[id="sec:ooforced"],h3[id="sec:oofree"],
  h3[id="sec:ooretarded"],h3[id="sec:oonormal"],h3[id="sec:oojettest"],
  h3[id="sec:ooseq"],h3[id="sec:oojets"],h3[id="sec:oochange"],
  h3[id="sec:ooerrors"],h3[id="sec:oocomm"],h3[id="sec:ooabsorb"],
  h3[id="sec:oooutput"],h3[id="sec:oodual"],h3[id="sec:oozero"],
  h3[id="sec:oover"],h3[id="sec:oopairpath"],h3[id="sec:oosplit"],
  h3[id="sec:ooend"],h3[id="sec:oorestart"],h3[id="sec:oosharp"],
  h3[id="sec:ooheight"],h3[id="sec:oolog"],h3[id="sec:oonext"],
  h3[id="sec:ooaverage"],h3[id="sec:ooproduct"],h3[id="sec:oolimits"],
  h2[id="sec:limits"],h3[id="sec:limplane"],h3[id="sec:limlocal"],
  h3[id="sec:limnorm"],h3[id="sec:limrays"],h3[id="sec:limerror"],
  h3[id="sec:limhigh"],h3[id="sec:limphase"],h3[id="sec:limlow"],
  h3[id="sec:limmean"],h3[id="sec:limmodulus"],h3[id="sec:limdiff"],
  h3[id="sec:limnext"],
  h2[id="sec:truncations"],h3[id="sec:htforms"],h3[id="sec:htmass"],
  h3[id="sec:htcoeff"],h3[id="sec:htproducts"],h3[id="sec:htcomm"],
  h3[id="sec:htinverse"],h3[id="sec:htsharp"],h3[id="sec:htnorms"],
  h3[id="sec:httails"],h3[id="sec:htlow"],h3[id="sec:hthigh"],
  h3[id="sec:htsum"],h3[id="sec:htweight"],h3[id="sec:htfamily"],
  h3[id="sec:htfamilyvelocity"],h3[id="sec:htclose"],h3[id="sec:htnext"],
  h2[id="sec:extension"],h3[id="sec:exlow"],h3[id="sec:exmodulus"],
  h3[id="sec:excomplete"],h3[id="sec:exweights"],h3[id="sec:expair"],
  h3[id="sec:excompact"],h3[id="sec:exframe"],h3[id="sec:exjets"],
  h3[id="sec:excompose"],h3[id="sec:exproduct"],h3[id="sec:exaccel"],
  h3[id="sec:excurrent"],h3[id="sec:exconnection"],h3[id="sec:extail"],
  h3[id="sec:exidentify"],h3[id="sec:exrestart"],
  h2[id="sec:comparison"],h3[id="sec:dcmomentum"],h3[id="sec:dccompose"],
  h3[id="sec:dcmult"],h3[id="sec:dctraces"],h3[id="sec:dcstep"],
  h3[id="sec:dcsplit"],h3[id="sec:dcterminal"],h3[id="sec:dcunique"],
  h3[id="sec:dcobservations"],h3[id="sec:dcpath"],h3[id="sec:dclimit"],
  h3[id="sec:dcsource"],h3[id="sec:dcloss"],h3[id="sec:dcminterp"],
  h3[id="sec:dclog"],h3[id="sec:dcpulse"],h3[id="sec:dcmean"],
  h3[id="sec:dctilt"],h3[id="sec:dcvelocity"],h3[id="sec:dctiltprofile"],
  h3[id="sec:dctiltexact"],h3[id="sec:dctiltend"],h3[id="sec:dcnext"],
  h2[id="sec:physicaltraces"],h3[id="sec:phtcontinuous"],h3[id="sec:phtremove"],
  h3[id="sec:phtcoeff"],h3[id="sec:phtscalar"],h3[id="sec:phthardy"],
  h3[id="sec:phtfaces"],h3[id="sec:phtendpoint"],h3[id="sec:phtmass"],
  h3[id="sec:phtcone"],h3[id="sec:phttrace"],h3[id="sec:phtsize"],
  h3[id="sec:phtexamples"],h3[id="sec:phtparameters"],h3[id="sec:phtsubstitution"],
  h3[id="sec:phtcantor"],h3[id="sec:phtlayers"],h3[id="sec:phtsingular"],
  h3[id="sec:phtinterior"],h3[id="sec:phtweakupper"],h3[id="sec:phtweaklower"],
  h3[id="sec:phtnext"],
  h2[id="sec:physicalcones"],h3[id="sec:pcdifference"],h3[id="sec:pcbalance"],
  h3[id="sec:pcframe"],h3[id="sec:pcellipse"],h3[id="sec:pcfront"],
  h3[id="sec:pcbackward"],h3[id="sec:pclinear"],h3[id="sec:pclocal"],
  h3[id="sec:pctip"],h3[id="sec:pclaws"],h3[id="sec:pccontact"],
  h3[id="sec:pcsharpcontact"],h3[id="sec:pctests"],h3[id="sec:pcproduct"],
  h3[id="sec:pcrelative"],h3[id="sec:pcdual"],h3[id="sec:pcrows"],
  h3[id="sec:pcerror"],h3[id="sec:pcloss"],h3[id="sec:pclossplane"],
  h3[id="sec:pcstrong"],h3[id="sec:pcmodulus"],h3[id="sec:pcharmonic"],
  h3[id="sec:pcdisplace"],h3[id="sec:pcexit"],h3[id="sec:pctestwave"],
  h3[id="sec:pcrough"],h3[id="sec:pcnext"],
  h2[id="sec:physicalflow"],h3[id="sec:pfcurrent"],h3[id="sec:pfscale"],
  h3[id="sec:pfconstruction"],h3[id="sec:pfrestart"],h3[id="sec:pfmixed"],
  h3[id="sec:pfplanes"],h3[id="sec:pftest"],h3[id="sec:pfjoint"],
  h3[id="sec:pfbase"],h3[id="sec:pfpolygon"],h3[id="sec:pftimelike"],
  h3[id="sec:pftransport"],h3[id="sec:pfadvance"],h3[id="sec:pfclosed"],
  h3[id="sec:pfside"],h3[id="sec:pfhausdorff"],h3[id="sec:pfenvelope"],
  h3[id="sec:pfminimal"],h3[id="sec:pfradius"],h3[id="sec:pflocal"],
  h3[id="sec:pfinf"],h3[id="sec:pflowband"],h3[id="sec:pftile"],
  h3[id="sec:pfmoments"],h3[id="sec:pfsplit"],h3[id="sec:pfsharp"],
  h3[id="sec:pfnext"],
  h2[id="sec:interior"],h3[id="sec:lcsource"],h3[id="sec:lcmomentum"],
  h3[id="sec:lcmult"],h3[id="sec:lccut"],h3[id="sec:lcstep"],
  h3[id="sec:lcexpand"],h3[id="sec:lccoef"],h3[id="sec:lcvar"],
  h3[id="sec:lcdetect"],h3[id="sec:lcrecover"],h3[id="sec:lccantor"],
  h3[id="sec:lctransport"],h3[id="sec:lcregion"],h3[id="sec:lcopen"],
  h3[id="sec:lccompact"],h3[id="sec:lcspace"],h3[id="sec:lcsum"],
  h3[id="sec:lcinitial"],h3[id="sec:lcclosed"],h3[id="sec:lcsharp"],
  h3[id="sec:lcomit"],h3[id="sec:lcnext"],
  h2[id="sec:localgraphs"],h3[id="sec:lgslice"],h3[id="sec:lgproduct"],
  h3[id="sec:lgscale"],h3[id="sec:lgtime"],h3[id="sec:lgmean"],
  h3[id="sec:lgequation"],h3[id="sec:lgrecover"],h3[id="sec:lgsharp"],
  h3[id="sec:lgball"],h3[id="sec:lgtests"],h3[id="sec:lgpast"],
  h3[id="sec:lgfoot"],h3[id="sec:lgshort"],h3[id="sec:lgdifference"],
  h3[id="sec:lgside"],h3[id="sec:lgregular"],h3[id="sec:lgsmooth"],
  h3[id="sec:lgcurve"],h3[id="sec:lgoneslice"],h3[id="sec:lgcost"],
  h3[id="sec:lgnext"],
  h2[id="sec:square"],h3[id="sec:sqaffine"],h3[id="sec:sqmaps"],
  h3[id="sec:sqhigh"],h3[id="sec:sqlow"],h3[id="sec:sqreverse"],
  h3[id="sec:sqlocal"],h3[id="sec:sqcost"],h3[id="sec:sqend"],
  h3[id="sec:sqtests"],h3[id="sec:sqsamples"],h3[id="sec:sqreconstruct"],
  h3[id="sec:sqtime"],h3[id="sec:squnits"],h2[id="sec:assembly"],
  h3[id="sec:asballs"],h3[id="sec:asplanes"],h3[id="sec:asoverlap"],
  h3[id="sec:assum"],h3[id="sec:asincrement"],h3[id="sec:asunique"],
  h3[id="sec:astails"],h3[id="sec:ascauchy"],h3[id="sec:asprop"],
  h3[id="sec:asrestart"],h3[id="sec:asnext"],
  h2[id="sec:general"],h3[id="sec:gctest"],h3[id="sec:gcnear"],
  h3[id="sec:gctime"],h3[id="sec:gcfar"],h3[id="sec:gcsum"],
  h3[id="sec:gccentered"],h3[id="sec:gcmixed"],h3[id="sec:gctests"],
  h3[id="sec:gcsharp"],h2[id="sec:ordinarybounds"],h3[id="sec:obinitial"],
  h3[id="sec:obprop"],h3[id="sec:obembed"],h3[id="sec:obstate"],
  h3[id="sec:obsubtract"],h3[id="sec:obsplit"],h3[id="sec:obreturn"],
  h3[id="sec:obdisk"],h3[id="sec:obmean"],h3[id="sec:obexact"],
  h3[id="sec:obend"],h3[id="sec:obzero"],h3[id="sec:oblog"],
  h2[id="sec:largeballs"],h3[id="sec:lbradius"],h3[id="sec:lbcount"],
  h3[id="sec:lblocal"],h3[id="sec:lbpairs"],h2[id="sec:weighted"],
  h3[id="sec:wtunit"],h3[id="sec:wtcanonical"],h3[id="sec:wtcoarse"],
  h3[id="sec:wtdiff"],h3[id="sec:wtcoeff"],h3[id="sec:wttest"],
  h3[id="sec:wtpair"],h3[id="sec:wtdiv"],h3[id="sec:wtrecover"],
  h3[id="sec:wtsharp"],h3[id="sec:wtlimit"],h3[id="sec:wtdecomp"],
  h3[id="sec:wtdisk"],h3[id="sec:wtcollar"],h3[id="sec:wtranges"],
  h3[id="sec:wtconvert"],h3[id="sec:wtharmonics"],h3[id="sec:wtnext"],
  h2[id="sec:densities"],h3[id="sec:dnflux"],h3[id="sec:dnsupport"],
  h3[id="sec:dnpatch"],h3[id="sec:dnvariation"],h3[id="sec:dnsolve"],
  h3[id="sec:dnradial"],h3[id="sec:dncompare"],h3[id="sec:dnloss"],
  h2[id="sec:second"],h3[id="sec:sdrange"],h3[id="sec:sdrestart"],
  h3[id="sec:sdunit"],h3[id="sec:sdtest"],h3[id="sec:sdproducts"],
  h3[id="sec:sddiv"],h3[id="sec:sdscale"],h3[id="sec:sdglobal"],
  h3[id="sec:sddegenerate"],h3[id="sec:sdphysical"],h3[id="sec:sdwitness"],
  h3[id="sec:sdshort"],h3[id="sec:sdslow"],h3[id="sec:sdnext"]{break-before:page;margin-top:0}
}
"""


def sources(master=None):
    if master is None:
        master = (TEX / "graphs.tex").read_text(encoding="utf-8")
    def part(m):
        return (TEX / (m[1] + ".tex")).read_text(encoding="utf-8").rstrip()
    expanded = re.sub(r"\\input\{(\w+)\}", part, master)
    check(r"\input" not in expanded, "Unexpanded TeX input")
    body = expanded.split(r"\begin{document}", 1)[1].split(r"\end{document}", 1)[0]
    body = re.sub(r"(?<!\\)%[^\n]*", "", body.replace(r"\maketitle", ""))
    body = re.sub(r"\n(?=\\label\{)", "", body) + "\n\n"
    labels, cites = paper.check_source(body)
    check(not cites, "Add the bibliography before including citations in the draft")
    rows, lookup = paper.prepare(body, labels)
    meta = [re.search(r"\\" + key + r"(?:\[[^\]]+\])?\{([^{}]+)\}", master)[1]
            for key in ("title", "author", "date")]
    return expanded, rows, lookup, meta


def reader_data(rows, lookup):
    """Format the supported amsart environments with linked statement numbers."""
    items = []
    def math(src, display=False):
        items.append((src, display))
        return f"@@{len(items)-1}@@"

    def ref(m):
        value = lookup[m[2]]
        if m[1] == "eqref":
            value = "(" + value + ")"
        return f'<a href="#{m[2]}">{value}</a>'

    def inline(src):
        text = re.sub(paper.INLINE, lambda m: math(m[1]), src)
        text = escape(" ".join(text.split()), quote=False)
        text = text.replace("---", "—").replace("--", "–").replace("~", "&nbsp;")
        text = re.sub(r"\\emph\{([^{}]+)\}", r"<em>\1</em>", text)
        text = re.sub(paper.REF, ref, text)
        check("\\" not in text, "Unsupported command in prose " + text)
        return text

    html, toc = [], []
    for kind, num, lab, raw in rows:
        attr = f' id="{lab}"' if lab else ""
        if kind in ("section", "subsection"):
            tag, group = ("h2", "major") if kind == "section" else ("h3", "minor")
            title = inline(raw)
            html.append(f"<{tag}{attr}>{num}. {title}</{tag}>")
            if kind == "section":
                toc.append([])
            toc[-1].append(f'<a class="{group}" href="#{lab}"><b>{num}.</b> {title}</a>')
        elif kind == "text":
            line = inline(raw)
            if html and html[-1].endswith("</strong> "):
                html[-1] = html[-1].replace("<strong>", "<p><strong>") + line + "</p>"
            else:
                html.append("<p>" + line + "</p>")
        elif kind == "math":
            number = f'<span class="tag">({num})</span>' if num else ""
            html.append(f'<div class="eq"{attr}><div class="expr">{math(raw, True)}</div>{number}</div>')
        elif kind == "abstract":
            html.append('<div class="abstract"><strong>Abstract.</strong> ')
        elif kind == "toc":
            html.append("@@CONTENTS@@")
        elif kind == "end":
            html.append("</div>")
        elif kind == "proof":
            html.append('<div class="proof"><strong>' + inline(raw or "Proof") + ".</strong> ")
        elif kind != "break":
            title = kind.capitalize() + " " + num
            if raw:
                title += f" <span>({inline(raw)})</span>"
            html.append(f'<div class="stmt {kind}"{attr}><strong>{title}.</strong> ')
    def columns(groups):
        return '<div class="columns">' + "".join(
            '<div class="chapter">' + "".join(group) + '</div>' for group in groups
        ) + '</div>'
    entries = [link for group in toc for link in group]
    nav = '<nav id="contents"><h3>Contents</h3>' + columns([entries[:236]])
    for group in ([entries[236:518]], [entries[518:]]):
        if group:
            nav += '<h3 class="more">Contents (continued)</h3>' + columns(group)
    nav += '</nav>'
    return "\n".join(html).replace("@@CONTENTS@@", nav), items


def fingerprint(source):
    return sha256(source.encode("utf-8")).hexdigest()


def build(katex, source, body, items, metadata):
    title, author, date = map(escape, metadata)
    result = paper.render_formulas(katex, items)
    body = re.sub(r"@@(\d+)@@", lambda m: result[int(m[1])], body)
    license_text = escape((katex / "LICENSE").read_text(encoding="utf-8"))
    html = f"""<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="source-sha256" content="{fingerprint(source)}">
<title>{title}</title><style>{paper.embedded_css(katex)}{STYLE}</style>
<body><main><header><h1>{title}</h1><small>{author} &emsp; {date}</small></header>
{body}
<details class="license"><summary>KaTeX license</summary><pre>{license_text}</pre></details>
</main><a class="back" href="#contents">Contents ↑</a>{paper.FIT}</body></html>"""
    check("@@" not in html and "url(fonts/" not in html, "Unresolved formulas or fonts")
    REVIEW.mkdir(exist_ok=True)
    (REVIEW / f"{NAME}.tex").write_text(source, encoding="utf-8", newline="\n")
    (REVIEW / f"{NAME}.html").write_text(html, encoding="utf-8", newline="\n")
    print(f"PASS  {len(result)} formulas with {sum(d for _, d in items)} displays in {NAME}.html")


def validate_copy(name, source, rows, lookup):
    _, items = reader_data(rows, lookup)
    check((REVIEW / f"{name}.tex").read_text(encoding="utf-8") == source, "Stale TeX snapshot")
    html = (REVIEW / f"{name}.html").read_text(encoding="utf-8")
    check(fingerprint(source) in html, "Stale manuscript reader")
    check(html.count('class="katex"') == len(items) and "katex-error" not in html,
          "Incomplete math rendering")
    check("url(fonts/" not in html and "data:font/woff2" in html and "@@" not in html,
          "Reader is missing local fonts or formulas")
    check(not re.search(r'<(?:script|link|img)[^>]+(?:src|href)="https?://', html),
          "External resource in offline reader")
    ids = re.findall(r' id="([^"]+)"', html)
    links = set(re.findall(r' href="#([^"]+)"', html))
    check(len(ids) == len(set(ids)) and (links | lookup.keys()) <= set(ids),
          "Duplicate or missing reader destinations")
    pdf = (REVIEW / f"{name}.pdf").read_bytes()
    check(pdf.startswith(b"%PDF-") and b"/Outlines" in pdf and pdf.rstrip().endswith(b"%%EOF"), "Missing linked PDF")
    destinations = set(re.findall(rb"/([\w:-]+) \[\d+ 0 R /XYZ ", pdf))
    targets = set(re.findall(rb"/Dest /([\w:-]+)", pdf))
    sections = {lab.encode() for kind, _, lab, _ in rows if kind in ("section", "subsection")}
    # The floating contents button is hidden in print. All references in
    # the text should survive, including links to individual statements.
    printed = {key.encode() for key in links if key != "contents"}
    check((sections | printed) <= targets <= destinations, f"Incomplete PDF links in {name}")
    print(f"PASS  {name} manuscript, {len(items)} formulas, {len(destinations)} PDF destinations")


def validate():
    for name in ("D25", "D26", "D27", "D28", "D29", "D30", "D31", "D32", "D33", "D34", "D35", "D36", "D37", "D38", "D39", "D40", "D41", "D42", "D43", "D44", "D45", "D46", "D47", "D48", "D49", "D50", "D51", "D52", "D53", "D54", "D55", "D56", "D57", "D58", "D59", "D60", "D61", "D62", "D63", "D64", "D65", "D66", "D67", "D68", "D69"):
        archive = (REVIEW / f"{name}.tex").read_text(encoding="utf-8")
        validate_copy(name, *sources(archive)[:3])
    validate_copy(NAME, *sources()[:3])


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--katex", type=Path, help="Build with the package at this path")
    args = cli.parse_args()
    if args.katex:
        source, rows, lookup, meta = sources()
        build(args.katex, source, *reader_data(rows, lookup), meta)
    else:
        validate()


if __name__ == "__main__":
    main()
