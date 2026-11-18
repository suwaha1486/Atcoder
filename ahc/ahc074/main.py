# Sol（Codex）の改良版（2026-11-09）．元は claude__pairbank28stair18signedholecost__stairpatchhcfliphelper．Sol の作業場の sol_final.py をそのまま写した（AI）．
#   変更：距離計算と solve を結果を変えずに速くした，別の束の先頭から2枚先までの紙を取っ手の補助紙に使う（商品を出した後に置く），
#   flip の終わりの並びを既知の商品から見積もった次注文の直しやすさ（look）で選ぶ，退避処理を最小手数の構成にした，未使用の処理を削除した．
#   手元100ケース時間無制限 14,595.5（元 14,966.4 から −2.48％）．
# AHC074 / PyPy 3.11. Based on best.py; best.py is unchanged.
# - Exact distance via positions, pruning impossible moved papers, incremental
#   insertion tie-break costs, and cached SA group fields.
# - Borrow a paper from another bank to cover multiple mismatched handles.
#   Extract after presenting the product if it would hide the retrieval handle.
# - Fast exact-distance constructive fallback instead of moving every paper.
# - When behind schedule, retain cheap flip selection before disabling it.
# - Evaluate final foundation orders on balanced pairs of known products.
#   No future requests are read or used.
import base64, struct, zlib
PATTERN_COST=struct.unpack('<19683H',zlib.decompress(base64.b85decode('c-qvwRg_g%x3x{pF~;0LaCdhJ?ykXtBtVcrAXtz<@Zj$5?(XjHPH+!SAOr~>{Cjp)ozwo-lB;v~U%YRUs#SBXIp-L?KYgvWcZ3KDLlTB051A5@#U<x|Q$kXP91O|t7KDg9=<>T{GRLLlzk@%U!+$LZIq1YC4mlK3z-<mm<Sx77E{Cjh(?e3Y-R@&ZHJ43}y48|P^0}OH*u|IL@=;c}?edAgD&P)<6nE?Ri_IaIT_Tsy9p<PN?i0U{&vCtFddO~<!X0(FWVL(@$tKlY(vT}5h1}_o?CuTc$}bz;j*xQhic9Bybv5LUJ0g|jD_22ox`HxKQs_Q+UJ^1+7Pr$Sb8TG}Ip8)*eu>~ZyG&Bc&39v@h@{qqT;~C)D@!G|j@IH*MaM`XS5}U=qOwM^>27yH;&4@qC6<nm>oQ&6$nV-fSGzruOm<5~U8qjdX+=rO^<80J8@amEA#YrE_m#WJ7435g<-8Q+n&!!lkSng7yW=X!5lP2&|LO|4Bb;rwiz64LDCb)vt6ASY;-n&@?v{m`QR8#&#qvfP=<i&^bmb~ScDgL?KyV!-8FOpPTGf>UQe4I`gQYTBV`~KF+1VA5h0L-Rvz^ZlUf>$9hvar5#hKq`cRu7>_skV=16*T?Ab&`6DdoPFTds_(l+3!<U6v$rIHZ!h?@GC`uC2Uu_oSJmcau1(JLg|3KT0`0CU4zK87h~hr0&u-(v$1X=1RyJS6tRf4n6FyOBzWpn<bUbkSDTS1NvBh(Y5ZFWR??>SJ!D2$)j~-c1S+zC#UP}ny~|Wq?n{|lU*t4=JvZ)QcH^J9y#YO%Fl90vg-=1DnGJ=>Uy~h(!uR;D<luAwwV3h@A}CS_tf2$Y0^hkOYyhoSc%~p$+pO0jjZR~4X*y8RM5j(TiWOfYORDW({$Qd^Vn$ZWN)>+)X_~+TlZ=)n<l&TuH<5EPP)>vRSN4#_m`w(XU|Fz-6&BQC#%M`iF(joq0(+jc|E8}rK~oU<g!9C>3sP|wrVPlnV{pv=>q+O9gl4Db*M$P_wt&nyQ-yakG0j_wpVAm_0-sAc4CRf<s1!U1Ea0h%-UTGGDbK1q@P?;Z6;ZCg2u8+(p|?&O7{2yb-0-wz8)fyo4vcme(iNh*r76vwo=ZAJagZ=2<-PCQh>c5;Ig?h?AT$Kh8i!<o~@I$F0&kyC{l-=IU(ybucl}JHcNn=d(1vA*C*7*eOJl7WVh~7Ic;UEd+UbEOKC%A^wi6&SV>LKxhJ_F8LOOjr(zDcT<&D(DyEdbq%`ZeRnQo@B1xqw^SdbrwY(N&zGo$?PGq$<vR_eHjbyT3;z|R4vssp~3ZFP{QmrIonRgcEKS4LhYAwrJd}3`fvqs%DIqSZH>z=?k^I83W<h=~n*V>jn?QK_ekCnFZvOt~A*Qhqs{*cI)O=qJ&`RL4IbYf1<(%YSLKT|7J>82m`kgU+`nu5BV>}qjDQSC-`?&p{v<%ZN|uiNNFuDJsBvxy3tCU;qh+SJfqT`kMB1WNOk`btNgbylTzd$~L)OgimA1@B<obBwt~B2!VRsn_B3Z$HMLCaQgO2{rxH#Xx&AxKsS^HG7v!7Q161W$5LM=v!S8`BPd+9_sWgRj^3X=z8~?M3<c*rQLP(d?<7J%UzTD^w(%t9{t$imPkD*r3dAe`&$O0SVeW4wv?{AT{63p^m1wDl1C4?oAh!H*-OnWqMkQuOnswWb)`ElndFod(2W{d^3ls%L%w!bQM-w*r`)C^YT*UT+z&F+U2un_t$e3f<cWJGgX9)Hct~5Yi@PPR8-s%Pr$Tl~S;pBSEjfOoY@u3Tp-SU5zE(%$?n!Q)p^5CMT-L<;w|g%=<%KlWyV_BP=@B_D^%%3Hj?-$kT*q2mYa*SfsE&GF>)Ix{su9@1eDWKWw-PNm>K-z$T>M>LT_vV_(19p6N_RNAJ6ze4QNgXK(q)oC=gMo@tSL06jicux=sdI`t46fBI@rFjxAIbl>SZlyyR41&wB1zi7D+AJ>Gu_yKuV(tn;2~^iqTUG+a&E_5$v-|&G@-=x+b)$(qAW|^I6>%Jffd#DSKFv0+QX$pymd;V{QjsRzokLlV{Q7W30y-Ehj&4Wl7z5ly{W7==Mo9u6)0AbiccqR8S=O#Cd0M-9NHEFZkUu&0v@0J}$F^3TYrG(ZF3=Q(EcT|4^IaXyF#AtNXQtO_hE606*>PQn6o0@a`|E;Q7*y3Y*5cB66;cxK(m36so;n>LiWB${*3FTE*>k9c8Qg>|V(L_T?X$?E=i<F-(vVRXna$bP9W&NxSH6{lTJZGHalv+4nQ@m2TDic0_JyQs%Kn6Qj8Ibph-5hc!prk7{~7qB(7qeWBT`x*l;?r7`MKRnKT+ykHYm+FZ|SC7rAFZJ#c&EcU(pq9?hI8~VMilWY2cxtG%2T2M!7Rol!lnJtq})<P)C0iA6HErp+FV|2KsvbJ``zViW#=WAJRDtWzBrh1CmGC8ZSrJ`QbvbG0xI>i_<{dm-7oqm+Pn%NfHZHZ+WG=@t}eW#J>=+rK{I|i=1m9?Bk#jn+5sy0aXz#%!pJ0+16*M<<n0*S*hZ)6Q_uQpHzu;MfIMra+*)`1qu-pMN+rdPC-?Y3XE7uT`LonoIZOC>$3Y2_Pj4R<ut)2zk}`eLI_x8xRse&`Th8{f-Foh@(NScycP-;-4uQ6pGS9V#C<*DcibfBfr{giy!Nw2oc0uB^-{YV5ZBiVLLC5Z3Kyd#ZbJpIaJ3Yie=(TQ68`>!KYjGXLCb#r#wKWX0`{JVBlR(Atdi6TP#YdaP<&EsqVf(tef=@DY72ZEgqkCp&GG{Zc(?FLZ=k45zK+TnjZO{Z$7yFArB_(Y{*L=IIcNVgc5)o#fX!R8uV(f`_e;Lb_RV>Od`Lt96d0wp3_yF6*E>bh72N1b&(g(f*c*$~t3J{AZ2ktJ-51S-)rP2dUY&GFT@`VqLEBsE6Cs#(TYGjjaeiF;hD0O|54GWxF1h7-;pOkZf)-YJDo?waei0xU;D0dKX=OgZ<K=r^oQ+GSFEo^gAOu-q~fwmrLTAY2b;{=<g<33D+H$$oO(TJ%#=j&>U#-UWthczhR7xbkoj|>#nr>%hi`_k{_)f>R!2l^0%}^fx7B>*``HNzw$EL)sur%dRx?g2gLmwig=WBJ%nGf!wEa!$Fnd<E3_)i&2yoT$63cwsN*WxqlU6ky^;X$E{#{L&}{nIwSu&&%49Sw7g{!*t6r<+=>G`T!?L1xJ>jAZx(p^Bhl0*UNngub8LBU}4PDpMF6%BUX=7y`Dm_=fu)%g$BJ!78L$127-E9=`ij>1wCb}nXkUWzX@J4s4@erPy506;}i(J8BM&dLV+}|AeUOK|u!_d6D+Ekk`t4>^11bC|>b$^{X9nyO2Vq6<*CGm`L8W$fL1DkJQo%^G`CtY>wzlt7Zw=ZjMyk~~C#F;L*l@eda>lU;ug2X_tQ_C(F1J6%GKTk)ubI@anq#<1!c7;h;zpavt`cbHIt-g{??n_iDt+b{iFQZ_UG=_9w2fmlt^j}H(aG73^)7lJoO>Wbz64yL~+!03?kXr_Zj<bej@{Sq4g3tEQ>sNHQm9hbJ=_i>DMGUkXp=&sTtg%>PQa`2H;f0z;1JaHwswFe%iTw1&94KWS3^tEF9%5POpT7FoeGiX(E0d`AIMn?hEh00i@qu!f>h4UH-^7RG;kECzvE8B<X4`GZYqJ)@LsHuu%Sn$7)FG@}fBQ^FNAu0;s55k2E@(TaO{3d7&~-cXjSFf`M4T}KHLwb=|0I*pkgj?PU3sP#t&R<4ULPck*>1sXne>jd)hGIsZl`|!;F#K03;u3yOZ5c`@e@jM+IHzyt7@|>q95S%pe6(DM-=Kdweu8xx{QLQ!Eqv62ehiVePWDaey{D7Te#rgDAEOs!Ov^z^pGtstJ~uW$S%@iOX-LIHKV4=$y^-x7<-Xhvs0xrTpPKBOAo}YactLsPOm9zao3Y{QwjWZ3ywNf9^j>Q@znkQL9j{j^6{>k>_?GD;pi8k%on)#C7kkpcx`mV-G6tR=%*RF-+huuP(fn}`ralS?~0t!s?^d+Ty7n@eN8*zb2m_rv)WwuX%<^TMb(F0azoe^=*!pqrZOJ3hn(_}TDVQO#)4iK<6#x?vun85c-(A{p0ZfBL3V2?bTl*L6l7;d>KILB!!2O7aK*N`;}!O&kWFSj^Kj1Y)W!kwX)5VU-Os1?`a=&#T%l0z-6T=*?=NA6N!kvQxK3_Q4ig3E6%h?QLk}K-`)}x1aKKi0Bt2gCg;vMykLW5?I|WRzhT3Tk5ln;(?!y}$$v*?&)lRyVKK<;b;9TQ1I!Qhm9`pmXI-4{aAP-g1<5YV_R5e1#x{!o!dq^A-ds3Gc+TRgUz};|3TuT!Cb9YJVN=lcTgr8leNIaeAcB23r$*`AT@*e2WU3Xr-lbA44L22SvGn;SlpKbi@W9i3Cg6{JZE`ff!oQ#uKmN1+3?zF`FkGwpMRZ2|W$fS$(9amV1a}{^zT`@PDI=kl1F?udH-_?-8?i3Z*Jd~I2L$<w9!ywNzf`7N5QG@ZIKJG9TQw)_^D~(b9kvP#i_k=4LrLpuI`I?T(snaxp9hQrlP@lOE(u-`@Oz&wYGSpF$dwmj0Dc12DTcP7Do;77I=fXK^Gj$fC$?1_Zt}r#98^(Ujtp2^rTe<S0RBLH;D;f3Inxi&w?&aw7UKlVjS~nf_SwZ5=M;(UoywD@#^^R7uBkbT{JIeZOL34MKURP;+DZ|R{fW<cBLH!}|8QRaheSool4$lr%WgxvbHzd2;O(yDtYaO7!im-;W>D@u@1nd2a)I^d0&DiPOG*^zkyh7D{hdUmXU)@bNM-I6t@)?(%t7%CzP4qqUS*O|UraaXgx)b_phz68oFTRtX>Bf!l>>4Pg2mLWoyQ7RHNQ_(MdpNTss=i<U6c7KWM`I3iJ=y8Rg`ww~!MP&;FJl+MT`sVfQ_$coa*WFU&K-2!WVds8-w<5?gDm9uQ`BB=2=Nh`P(x?QRFZ5jeV|P&uBNf3B-ZL=*Ge!~5j%-jreYo&HHA&nN4nI^{<7A#Q-0%$Pij6}j~?c>+Io^y*qrQJLoaG`R&_i1v9(^(YE)_?JFF`$hc%@3&Pq2DT0?5%7PYaJbvvNNV1OE^{z}VE@}7ad_Mx8_STRfM7qcc~EWLHI8}_}AVu^h{D?n9mk#EuV(zaSIvBFhh%8Kw{d^^t=@%$8<g6}v;IlHZ}`w}15OG?EbroUFQho{_2vRE!TEk&sPDAZvdYHX&SaQCE?JSX2=(#)Kp1024K+_C|-I!01U2360J1XR>pb}bd!GaF)zqtR^v<Wi3uFjS}5Ro&};r=A}$&SlMuNA~64yHKh1smq_kS0foYYY=O_15IpAwXCPJH?l7q;q0@lZW`2hC3?OW!m6xahW{12VcTGop7x&WU2QM%Uyn9^WF^ybbz>~H1r^LJH#FGT;@CTgYX+|RCI9@x8u{3k$~U$^=-raY{Or9A*SUE29XR|tez(+q^80Lw&w@&iu!s2VD{JRZ>T`>4Q_zcatOyjUspyN=av)RzN<ensl9FaxN{a&@4uHJZqQ)&qnrmb)`*Q-Vp2i9t(2bVg^63ItU<i3^g?(jN{c7ei#j-K0`_|aUvDChay>p2eKOOZP-x^b;%c$)=ILtyAcZ0>S*Ve@<N_)m1qR+LBO_o!7O}d6eCHp3FKf15+-Z`jfe6+Wiv_O03NNp(wCogmxaFJE);{*~=aqTUU(CRGG)$MYtq%eE1O6t1<aODd3oQjyo8KP)4dg3<9GL`FrDK!DyyFtp}ubFhQ=BHXF;beJqmL}4cn$h}e3wx|7IpYkJcR4@lAxrfH=NjZPqb<kX9?45>E$6(q-CPtViU`gy2OcYd5?%?{s2%iLY^~`Ix$g9`;NHWfhkj-jUr@i#T^`1Gj9b?vrA<R&dh4Is)Z$SM&G3idJ(eoeP;om=#!ssmbPFst6WUo}5$y@tbq_j_jr>>8Hd$;s`g@)3)=5P;AQM+zR+=*Is?a+XnY9m^5O#kftOsl8PE>0u8ubAGORw|Es_oE&=~Pa1i>BRS)dsqR{FKbp53-K>3kqDrc3L6-m%g*YmMFMlIN~zaXFL>fTXN}ss(p#R)6LZKTkCG!WESJE!iOf<afv{`-41Djs<m?)NG(zDh5phUzZ)-G-ADI=+&2-oiUVJ-#glvK2OY=CKbAV~sOu#MT_p5*G*l$IjO2Ae{((Dk>T{H&E;Kz`sb4s<r6tx()=HyGO2!GxDT`&NDqcKUo%KNfhC>!7;K{MF4E|Vw@{Y4d5*G$4;x^*`TikoDr=>K4`<Idk&T_7Toa?Ea*IL>I>WrnW^gQnQN&;}zAX3^2c}iZ$tUF{S%6tL$455k|!Fx$n;ODb)QXAtaNo<Oh*IG7J2g^8(N6P<%dqib-8}j>C5X}|3<xeYZnfwa-DABAXtlY_7SQTv#iKS!J_u!`FHEQ5GOrI4+&Cbey)@_!;ydQ#(oM6|_lGnDN^99iPSUOvi;@E#tKXEx`Fgf5A>T(%1{AiP`hmYW&=%3chPFg;{9;IpTH`o|iq%qm!WF(h}oa0+MrT`?E%-YcXgRQlHX3r#s)uCPnoB3k&^8g+17U9K<S^I@rN`8VwXTuFk@wzUWH@ptZ;FTM2*^}u1OzQBS41|g&b4)kQ!*vd}$QDWaa&?Vx+2NMPBKr}f&o0zweLF+~c&XycSRs^nEo*#AE87yf`#IzOg)5!XlsHe=-JbEXo@9NH^;(Xb$08|oqrOJ4_RUE!!>Mvd&G+V9O?0J>v<xJiF(jt}me@L?t#$n;jp3`K&rPYxdaS_!i(t>Jy_Llmn%H=~qWei6b^P!4QU9@#_Pdq!`+R%r>-W>m?d%nr@;l=^Qs;}4?ao<Izl9kc_NjfOz;J&}A6o@`WHtO5|D}E7J6lZ2qLZn(#nkcyIjq-Fl@oONYW21kUybTV+c3K0H5o3g&9!S1)l#A&yV&!M_``9_jSDYAb>pB9|Bz6U_>DH*C-+gwP&4hZ)%0h5KO5`MSzD6oO_@wuA7U2;uSN^A+f?eLsipC~tcia>rTqa>geAnts8S_;6%t9NyJ#{<s4aI?Uh(hCq5Bbd=3<SnA6e1)?y$s>i)i%@{l{h2k`h8)B+zN(-Hqt&7d8S72;M2UiAzM~YKODG0lIWD38|``pj(IANu7dX$HTvJl1Ky8e@*<WCL~r!hie5qe3(VEe_S%HAO75-1g<?;p1Ij%(crzfZ5oLb+Dk`DG_>w1^pKErIU1cp6>!-%+JOD(4V_-lHjwgA*exG!J%U6U!A^1fOHE0&)G)P&_OlI!NE2GvU93+U)mO16@)p&6#`@g0_BzB4K|*!yfEBkfWaXtc+Q;^daO%_a@HMOLH|S;iq~qLLNl22+MvceEryAn9bs?*w@Nre!pwsBINO)I=a3`uGV^Q5bp-HDKj`n>pcUnHn%dEcQs!r>2D{EQ&s{bH|KSS?*#nr)7P&J%!GTCf3J~cuA(D~5oJ?2wb8Z&-Zn4*CVKr@fXN!M9!Ne>d}Tr~cs*3n+_RK}BGlcQU+=!A%N1={>ouW1=7vo=n#PCLpYYU&O(93#A!PqKGU*zx*Mf7t!r@jA-V(lx)+H<2x&uWP$;v_{OKbm%y3nEz%iZ|j&xFDv3FTTdV2OEKr|8m0g<^q~Ev6-i@F^*5@@q57=99-x-)(%p4glh=C9ez4ZsmQ35wj@noLp?+XjmPsP`Cnh9a*3RfYD`W2=_Y_uI2WnT#1Fz0R8_!t_6f~8e#SYi^vr*#Uv&Gi*zz_a!^}aL|bjeEk9Vo_epWa6ejP^J6nN_yG+2ad7CtcQ!lzoU4e~`}HX;tCKdAglS+67OIv<mFi1fRf{V_sYJM>}Ta{470e4|GnbUZu0HR@l$ynD{=P^|$o?CtG8~eL5c{Fv|C^Uwt%R&mZ)q0x!%3O8XQj>};4|g=O}WbQi0U&kkEooaB>jXN-@&x9_d9>`$mPz8?=Ceu6c-;lZEDxUr$O$WmCV$V~o!G0xQ)DhRtH?eVsjbn+5SXVqnxPLxsX=^V(UzZMNA*jTt(W_Dq#POz*N+fT%0`dR{OW~c0H|52m(%J$mD)y9$r@{DWsspomr_g>9ni}W8DGp4;^#^t4rE+vgT)mC`)F_P(I_+lw}a3FoLMCVv?%M4`|L#2=DGIlSsUum=8;ruohGXB*k#-G}fH2cx%UFoQ~mXtjjjhh_jiq_Eax9H5y{+%VVxPBS5-N@hM_p|&h2ym3evO)apS0BlelUy30_I3RQR{x$a?$ZU9__rF_H?v5-oqy^pS{py!&bwFgHCon*c~q4_uuCL#Eed{kRVUd8y=_gbq_ogQ(vL*e+(x15r^zR?AcBedkj{;RgARfeUUK{;{Of~FwC?^hH2MI-K4E$NI^PJUUvDYVgAwu#^D1QnL;LhceF3FkLL=^5Nz1^D+Q=k5C99eLL{i%`eJ2q@61sIEN!?_ZR<?)SadBKqw~tIY&qa{k<kNUMMRtVTa0Q^}x^hX9xJuH}CE%ExvfjmmTJyq+OJtf$Oiq5sZ!<z7i^%!^e!jdh<dVzh?z->Dli47u9*o&f9?MUtU1vQLdUr7<Ox4$YBim5)CRE>Qm)xC!n~sv1AH(yxarUjQsGO5z(wa1WRrYA<|9B=f&81<~_>5gfcfy-F^n?33^gi}fYAEb}?+(sbnTqk&&vKE^`*Y1XA&^Y`EU_(@y&3_o9FL}TLAeLp9X(=|Y`Uz_$l>>vpFj@zbYsYQSKM9Ws?SL=*G7iB`>wY<g!8tLlCOl`Ps`<M$b8p4^nTZ1w?j_3XYlI>=_E&GxW1Ho+Dx1B_nld@5dEKfdMBud`r#~E3bGupF-X3H$v|t-vpyua!<_Ywe65EiA!$7)Ts=)2yOHu6G#yJv>3a8sT}kQ=2cJ{8)c9Cl)^MeqaHZs)WR?zOoiJL?g`=H@;Ab-TwX9(jl5bJ@o#XpbNe|>Q$0WnqOOWK&qx{uTlpXy14y$umbJ$9&kB+U<B<#a3Ja;yPxPd;635_lwRS%`+r;u^4SUsD?$|pb(Qrm2ME2-=&+&mrWD;0ZMlfT|XhL0lyNS`fa4Y{*Cy0;b$53a^$x?rZ2Afrywcdj*>-B^~9DbtbVrl9<5$dQxf8VPa;e(@ac&TM<|oGzryg*f9IQsW7<_kiZNjhwk2D>jqyr_gInNUJ?bt@qj0axlbKwi?YC0w15z#G!dU3;mnMHj>dI!9LsIteN!YYPje<{kW2vNfEvpM)Ijlz6id{F<ft=Hjz1|hjpi~N5C)f?YRx7b6-(c*YUi4c=Qrqo5a49{++I#6^xA@eU!9Tj*9%!CZnc}ah@LN(jSngLH}_W@tx(y<GSkHklijjS+|Jnll-og^!bnb*tuLSneBd&%dGPtx1BoJ=^Dx@`A*i!&p768ElFbC8v35YpD_6M^aVMezx@h|`b;XxLQ3qR>0CK_{yVC-9Bh9~uDBNR9(KQpazE7yu;M!Xm6U#ybEIX>4!O^yyOVT4@ZQpPdhmu^#AzE!@F{+<=5Imy4ehR;ry5&_uVFQ9ga;I$kE-Zu#=oTBLIMZTBu5?GXGh5I>`rz(w4&YOtWzwWKd9#|zHOBQS`Nm{&N#*J)^S{ade$=v^_SRpvhV#3%LcUu9b++E+(#GKQT3ts=CaE|$)NqX_QR~^1sraRM8{RK(}`1<*9_(rb|3qY`y`R2JUm-nPoj8twGz2{7n+krf72LR8?QX6>*2Aqki<qcYi)l~aZBxye&@Q8V27XrU3Is6FHUCB)l)UDHl@aTks==GLU)SsACb<_=yR7<bIYrc>7?G-q|2icjUFF_uEdeUq|uVN@kQC8#Wfnty<Fl$+aK|S#lb|6R&S7i)I?Wz;Q%>d@A{<b5;7Pr4tvw-0J~q4UX5nMtPl)6TtgtJ#dO#RsC*i9{!ad#m;0jy5lD5>spgv`j_eR@Li8!VG=yHaP&wH&5;~JZ>oC8uXkkWMP7fYHPd1<t)2t}|JzoC|eI`{6S0BO(c*wOd$2Zmias)T)3Vq%o2__=#eAb`r9*jEQ{=jR3Zx`%`Xf}|%z9&KdyHoPg$Ma#jRdm>3JoU6ba}jkmUfhcWFpVVeN|e6~K>HWq{WtnM?mklHYc%*GwvD!@lF*9aVBPhtw%0?j{4>0}u?5Mr15Ek}a&HgaU88~ySY2BR=Zq%RRUtFB2|fvx5y9u|_NT-}Sq9_3{UH4+B(|_8S*PTs7EvWdJS4Hzu;$v$eTKgxOBI-FnoQBy>ZK+7TU{o?S;gV4B|4LxEv#Wr1Cvr`o%OYA49(Y<d8~699BPu5m!)viSe)e;oYcyK_pP(oUX2M+y`i@@k^@J{9O@xVZ8E@Z{dEvN(wE#?*`h!+U;9%~TxJ`lS>cA*z7-_5RnNPxNl{g099$CtzUf4gTLjCDf(Z`8Sk0;MNU+Xa@^KRq&;SVLs-~0?aLT~YJ^cn!IY72L1(j?j{XHXlOe917h$g>4cb35{m-N16w3zVFEVOPAG&GSNd<awYv<KG6)}x>&Y@N^R2QvOk{{Az3bP1kMX_F;Lhf6fM&B5QRLQ%8O{JA9fwy648NbWtvSPTUygGOZbeWAu<kZUX(1>4qx@&<9tJLtX{xxAu{hv_20cI|uv$nTjIN3YWbF4#RNUxIt8NvV}+9wla8iMal_(Bm!m@txiDjmUa^?Kn*Q4#r#qYrfHw?v`|x+o<hL?Li-%lq>Qp8d6)=k(sXPUMRK~$?B=h(ug*|F3Bf)V7D|v4QkUpZK&nFRvI?gPVLXozeqpzNkNBfv#zu9^g)R4>Axf?^|FqnuScwOWP@ZR20A_-_Zo#O)g@_#-KjV!PpE{jXKjf{W%Z$<sv1lx^YHeAy3-2dMO!)7EPX&C`H^IDEci}`)u6i)_z6Bg>1Cv)pqlbheYg2dK~{E!1@C0eLJ8xLIab<uQb#@#$YJtEZ}P_qa>yr}!_H>2`TT5xPe;P(inm4czxo%<$OY<=XAY8g()<3F&W|GN{6ywiV--nyXQUP9YHYuWvjn(DfE|8_wtpbsedUkZ0n%u8eXT!`v*V!#b+u*aJ9~fQCf>Iux!tmxRQof_Y2C<Yf7=CL+kZuhyTtiMli_yQaZ=SXDmxKtUk101iK5id%i6-uSrs^@zTd)5r}FP5g?+DiV3fqZG`W%N7&6{Pbu&=lIg*I3`Oz(OrBUOw(i>-4B@<ww_%K~xSDUO~Ok3catKCdjhGX)}BnWL2ot}x_nZa*+$O-B?OhxBY7kQ}I$6Q4se$rASxh!yXVOfPYc6F;{m#ap7RnkK!`2~7EJ_=di4Uz+Ho<xC=R=9ie+)Z~C@&B?io3&gIt7i)L+~Bk9{kU`?+sSnX-}(r9e<L#<*GChf&v|q_<L}n|oPC*g<M>&6T;fnet5Asq^xc=XA7$xoZ&9qx_73l!ujz5l=r+QVp<3;<BWnK(sl70rQNs%PofeIr?T$ALGW89#KYtl1^gerDSq@zea;Uy5L9djC;bY^oVLac}&6V438#!{09&w^kq*Ca6Bc~yd`?y4LbZ?JjWB+2qHTmeBO;l$FD0B<m)z+TCaw|~Cny$MXa>M1b^uU)th_Eg>behJ4(bH1NO-afN-D&xPL{d}F;>%xZ9vKfQERs?(UVg$e7s7$T{i}mY-(wA%z$Yj1oTXYcd<~P+Azer=Yaxdv@?0)xJu2`N>-mqYhojP<LkB}Uq7IJmSNPNRQ+fks8z_@CqlWcza%!!c_GCS~pnqjde3$~jrzGJtta4<OXE^ybCf=GwC&+cGIHzW^#X3x0b4AxArADQT=UQ4wGM}A*lSboBtI-y3Z6UUia7ALYd@|1Wh3$cJ{vZQYVnxH=kD8@ZVX$5(auXld()gy9gWcT4?k<9?HtKOyCMq2f(f6ZU#`?#0*4Ok4S^qdNcyd48|D#EK3F{`oJFvqcjQ;d#E_|>rX=DIiS>0mzj;QW+Y9keUkO8lX=9}n9Tgk4x(ssB_adW-}$NY|RR<OtRrFFJ%{3AQ#Yxq)D)SrXyhx<r@Eq2&P_J7C+I4c6a{mkm=09NB8qy58w@3+2;vCo(FWpS=m8g@TwyzaLvdOO5P6BkAL!z%5_SQ}ukwQ$rpYGEnY{sE?Fj&q-Kt4U-Nb*p<JA6;~gNl8_x?)=}kOux`&=y5?@I_zotzwdC?At4@hqeZlj9)zDG$pRA5Y)!1K*u4ST(w^utcR`|uKjr+#<)og{$)3=s0de%Y<|EgvfWb2BiBJ|TU}tp;8lDv@J_wHvLH(BKHv6n&B&IIXi12lG`gpn}vuD(949Ix^E|VPJ9n1>NvjSAyGi&XW;h=4xf}}Q^84PBeN%YQN`b2x#pH##KYwu6mdY{h^(#iG;Z;s%5_{;jyQdtqQ|3=qRZsB8FSfBT<3mn@W3af~6w<71B*QM^P#E_>_OV5YSt00^jPsfq$8`7`C$RVHfqqKxot3agfsje5+$r_{Zuh8@rmdRhyKP|Hjax3H&c{{tV)Tb`9<{)o0hF;6V*|o?hQ!I&Ha3SbjQus(LrPR|#5+Nj>OH68>=rTw${x{VncY9nOnd3g8J-H#`8T>r>jz>0nDz45AeODyD+v{@6dKVYkD#)6zfVvaO4#>QsWYUA^YBtSEuGlG2p`{l(4@G?`@mvns8~(1yT4+BmseHSn(>d(wYW+f=X$PI`wn$>x#osQ_w=RQLlBDjOD=5cYMtLShsfzWo)fFd&B$r>LGTADaeTqX`m&4yc-YzFKmQE#QZ<7SlLdsJiYthXQt_|m^CexwRu(!qbk|4ef*Qoq><q*wAmF|$7oIACxm!nk47mVp~fHOLpJwI*LZN6+^{PonsRC_InsGEeW#hL$oAN#Rnkiv2v|Jp3k^e8J4mulaHiWU!lA3Hg_|BGY|z4NnHJP9y6Nq?Tsl^D>_ODO`AuBDa|qil+c{Yjnt7QBCtW=<lFr3rr@JNT|hbJnUVoRWt<Ep1_Uq~E!eux8k5RD)TkOJaA7Ydp*T{)5lvC1IX)Uy*vhlrGd=*e8SXNeL2Z0oEfqsXy37d&yZhrGN~QX7umx`U6)!jB~cdF&Bk@F5rp$i4KIlQ_+~}+<<rI(*5CUxK&P}6bZ=|acmUiHxt6V0ZYwi<&&}!8Ek=llJr)I{mRUGq?7hk<vwys0cJOpM9^9`;-Xb?kS)PCceD{XHy!>^mYSZ<p0+2O{v@m6`Yi0oEUnD(U6}DLGI!W#Ve+G{M_AE5K_1f`D8S*+=g!CA|LyiQxqFVz$601sB5P?GVXhXab`czEnSPCC=klW<%uAX|a#I^Y%Fb*%<O=JPG4#&u0)3CVCqa=1*akU*<NpSGZ?GtgS%X{^+=X$d-4ct*G5ulZXF8s~PX;H9vo8Jv{B{o(JIa|>!`p2jy%92x{$GUGPd4QoRsQ1&A4?RgiD&eOd<&tFPzwEZl-^yzRi1ILS<SrkXK~0jx*iX&`D5-b^b@9{S@HDFl2Z0_{8lvQ6keH{`OHTlcIYQqDm~7&z%p1u_HQX1`J>%nA7?_4yWCYNCihX!OH@uH?Jp0do8F_2)}W$Cb+zTPq?~(b_`4#%u#1}{wd{nWcA~&n>BuaMxsgsk%3N!*!>7n-1uPTUYae?#5Px3?M|}u?Ze>(KR+M=Peend=iE4%M%vRwmzd&bOUi|Zkwe*S6#8wtPl$2ueGr`f8+5<8}cWA$%t+iiZ`87Vb?+>{>XE#1tSARj@q5c!yI>|_X<)p*Ya+Y>-P=3%OS`zK8P7TgN)#FeJL!}%u{nA=Pfg9xj<a$ag=uEQvVSJ~M71YIW&~P+;wN<d}ejRH+9p>&s?rrAd!}UMeTbGDl3VT<inaqGYbLzg(IliT$V&Tx;tdewK{9*c1+uC$Fr?(`s+u~9}yK(8?^l0yF*-dZ%A@QXVI~LZ<8Bvx);cvk$mVGL^p1L^8@tvhMnt6&u8e4kOUq7J6Qy|7X7QD-JTYn9I`=}l(yHb-f)BWhh5-MSnoS~Ofvo6VOiaylECiq_~n@zq=qG6v4_#heS<>jt`oWwi&kX6ppvlTU+OhBc&$ZmM=M=eM8yb*e?Gw}9iGRn^|n@JDJh%RoCWvE#?R-rb>_oo^k%1vg{$J9!|T4&J8p%(C)NPrRTru;<;x}!CrttQ%y9okOUZepeTSqVQKzA;||j@<{}oV1F5ksc!pMQ7D_;zBdfx-D`UO8)m9&fs0~Ea7+OqM~ngHA?7PG-IgpMHU^G?@P};)v=I95_=Q=JmrDjfld!w4!;sQ{n@Xw;9aR$;cpQH(4rc;kkRH)w?C5?2U;utH1zIzU1)C@+*k}19i-!2Qj$$ZJgzSLzh1x8)M#%-Z7-W}*M_*&QF?a2*3z&i;02(mad2-xdbtN3y_VdR+cs)bIVz)cjl7aa=*b9+Vc)Pmcf#LWKCBllAv4`c1%%x{ETeV*QxCJTYl~scb=2|@U27M~0<GbJUt~Qrn1VW+s14<?45x~pvnOHCvj5%7#c;{Sx{y7+h1)l=`*im+*`k-A?l|GhHjurJZ%y&MO8$d>;lH+=q_Evw(_;E&lb(Rgqj7zaxVG~)&Ofnp{yTPdGds75<S@g()ug`U{|}x#zH|ZjDx&s=G3Jp~UP=TsBr;xqStpt!Wwf*fvQ^{i0kmcrUYUj+`a_23Ke+By)a#8tuok3;+uE0vj%kl9Y`?DSWoyH{)BE|px;63(Y#LP*D}0wDakbw-4HfaJ>}XOkKh=7B@h>Hg)uQ)CSrlKKq|slmN+&XRClqiTx#KS0-5MY7YX{)bCl>Y&%<WMBI#2G{M$P}?*W=CyS=Sw8&3o3ss`;}PylZ-Z)K-wpbk4T=BEFv0V&{tZg+6uQtljo${2@I<Dn823w)sl-qo0k>=k_ywLf^t?2=w#K1CM-R``Rz1E;jg_fswY>UnI2+*MDRz=Nf9SB!dOt9>{8wsPv|m$`7Ik|F*v*GG3VkFL1svmC#4Wgnk|&9&4AykGBCn;JtNVXKK-z-F-a&!T0h%+fV)z=iBIW1@72${Nl7c(c-LqOO!7k3fWCR!-emxqaC#V{)Qd!<$OvlOB$_9wkqLU;7ZHYyTqiYlroiczTMrH*pgQEp{(=C-MjwxUE=GKU4p)LPUFH@4J8rjCI_?|O#Qh?w+pG1gs9Y8h&ElgFaP_E@s;iv<6PjFLnuZy?LY=@Lp4>0#~RsAop0$a28!NIf^Y9+vHCJz7fDncFAe@2Q!i>-`gNKvh2wWazqRSQuxy?p^zK2}{f+5V@pCeD4Eo$)=p43$T%5!n;Vv;?rvbQC*t=NssrfwA<YTHb5o*%XB8T#DRO?M=jN+Q_kgz-3E&HC{Y3UEza-YrjVpSjOC>*e(KdrA&qUG)=<a%1Zq7w5;bL}J7q@&(I|5j=X`%O2{)oIbk3Gm}VEoEIv6uUX51?1IGH*kg<ddj}BYEb8oD8VB=6n@9--}es{cj(62&qtAeLA^Ia<R@Xeb<p@;ONy2awA#{#@h58tPO(6)>qD~FOgec!N_#{jk?#7Sa`D)&&#ZLX@HGq}Ys?~hwW5A{lN7H&s<FAc$gE+$;GHMSK@Hbtg-Wo7?Ze-6+6EU@La){L@j0wGzH?vR>d^2y?2S@fV<mpED|F97YwUN~0-u4}>&M!L5z&5q3{SL^w=zOslT0$=6~inN`}G}HR0NJ{9X_uKp>NKFCEu8q+BdT^<btQrWAKx3Z}lP9o=W@SKP^chbJ(?#{(wcmF~`_VD~}>}qMHucSe-!yOu)|uLOWU6_ty5=n)|z!$G`BEeeS>}AHab+hTj*hZ9RPOJ+3F(8NF$QZghsrj^gY=X8Qr1YU?kcq{Vz2=5<Sl*mFqvpgzTA4&(l3?Q1%>QSctEFY1e+m6iP{yJYM9*L3ejlzf)Y<NN!^zC|FB&lqUwgU>?`X+yZ-8^2TkU^VL7Q>%?SrS*3hBTZlto^lW!2~)OLn${PxQEmyHxdu{MrRiC{pJg)?y;t+0D3!zCtWHK69UT7Y`*tLy4YG`+x<gCrY^`J4bp@61C2kyiXX%2jq587<wbbNH%MG<WVwDma`)5%ltM;b$R-^shWF<MalK#$L?WGG(TNaDuCs-rA;4tYYvJJA;@<3m}2j9>m-_Y-ESee~c)GBE3ouN4}+fi$b^PQm5_Skp$St38l7eq}*v!`>Z@F{wi-xOxQR-s{kvA^UuNN2T8M1>2W#z!ro@9RJF`<*_5pBMUe_d<R)$)mi!yY;ddzN>#_WxWP|@MQvreFD0EAoCgHqXk;nNJ#jJi>j^AvQhX|8*;%qba5wHaE`vA7ZachebA-;%xfln)ZbRgANpLrWEKVJ!GIkJzERGO&g1Xb+beQhLPnk9llaJHej0@Rtv}^^+bDn93PbP9rM2GDAL!HH^-t-|Uv;zBtfP^(%K9TV9A|tcVHx(4#I(d3aMN9Knd6?hvyv+KmV~Tw3E}7Wt_)QDfMctXb90ka!#=q%Pj+hrUEmVPA++>6_Wzt5(6983t0yV6gbX2*hUKq+Gj_b-8{&+$2$fhXziFKR_~gPA7$9MIUjB!?TtOGQ6eN>m(k%38>_KWP0sLH4f0V^CE&M+ACAq3?$+@}N>FO}>Qhn(fN&MjVRs8Q$vr@89e%9eA>p>kvhyVQ_dHJq9)pqD;9r~%c_QKb9Yc<<O-Wp_OaOr_QlCO;lAJVW-n=aGeaQcLhXz)|%%Y*mD<-Vqb>Vqn}h8^4&{+8)_Rx&>ssVJi*(9-r3M+IGJp}y1Ymd4`xN%)%DBDgFEOtKIHi|+sZmgxjpr^&)U$rY2X`%yQ+t7|PQ>Ri}|z2Ey<l3FvaWs=456|}dF*Rd|Ttd;~)PpaUvYoYyw(haq1#F|VGzrV2ohyIq)QrHa34KIz<$kK_vY$NMJpGju5RpgW{(og5eUDiA7(>hfk<(qKiWM*(c&%qhXWQSI!g0r#jrCG_@I*)ys34OPqH~P`@kI;m#Y>}4dy0iJg=)whk<m!`s8^~PtG=A_og4PQCWZZ1IC0D{T(Z4@ikw<2tK9l9LoYkMSwq4b}a+B0>L?W}6VQ&%i&|hKbdT>iA|3aNF&Djf}O*w2ny|qq{SimCVIYu9yrjs7pDgQ0~zTRSz0h0JB=wU+7zLD>0>TxXz@6^PxmY{mUH$RKoc&q9+*fgKaSH^L7hkxpMfu6J{)OsFfnFR(Y3C&IONqrLNEvs)0zmN4<e5}9()}*J8;~V+ozI@=VMGRE%=^*)qTAcIe@H6xPHBp32m!IBOzn3v2FwhT#D4ueaN&QrRP8H^eftznbuji0q_fd!OG@b6J{}#Y*+r#T{w_MV^<hsh_fMoDnGmWlm$(f5;ubuc<Og|1s`vO;a1i{9I>c_!|0cdiv-DjRBNCd<ENfO5?%>kEJw&RwOtkIEwZ)F#(8VRj|-)3{5+?ecp*YNjk8ba`kG#dFj1uORfw@Ds+CWubN#_@vhEvF3stGIaOO5C)qf5P?7^Y^WbzJ-wfrqdH}b^X2f!S8MO2WI#=__=<Z?w8<O(mo~syzFZNxN!sD`F9$;zx@$Pe*)=DfXpvgGk@AwA~n^;C#MIJ2ilMYez#u!fo~GnWA}VyKb(x0kQK>bOD!%H+K^rgDnM>_t*l>WW7w$xRPif2w1E1l2fxjSYl5HOFG#Oe^_y*p&+IeN5ruGx12)?i^eF=Kn9FdVidkLp-vt6bUZ9qLEKwOhp$)gl{yP%u%;3FPOXjDb>x;=KfBIIwC~7tzGPp-d7^eH+zh>?)*GFEvf|5;#Ksip|x$h;FmX<-%lRizweviUWvT7K!MdNCl>l0T8=B+N1WF*QH3rz@qI=E@*Q~TZ8N1NG0>LLd{6Ax$m0LyQ)k2(N#$U;twNlr>mJ@nLJWQ&0o0$;{}bgID+5n=THn#soTlg5hD=|g%ss{Rn#%L$<5ky?{pCKJ-jS9L0iB>&ONxwxKMI_dw@%f0F4Wq4z-m&2&CJ9HZr5<5UQJ=YLlinJblV=X6pk=n1v^&^s)r^DlY(C5+qFFWn4d-ew=4C|EFn#dQk;JkvL-iZyjWz#A)gtf|n2E;+5()nQ!*h{W3zs*Ij7m?%op(Lka#~3yOwW!NT1FVz(hfLapN-b|=$zEY~SRbx>3Lh+js?OORpVkX*IG7F_55@G*C3cJzTtV%RwL8@N2l8MO)@?B3hmrXP{gahH<ciB5Qc*@g2T$d(Hq-L5L^_1N^>G58=t$4JlutS~{0Vq_9cm}Epv;&0q3e8ETl4c<(Aj+)<CMgrr^DV^>Zd)KXCwNyynm|^eFb|W5o`<^(a!$1LD1}f<&?IJ|39BKJEkvD^CVnbF&&Mc9@h%=<8Er{o~*&6qX$2ipldC7SGX1$SPobIl5}&2j%_5zWw0KUuqR`|Cy%Sq{j2&$f^Ho47WWEWjH-^X*Vf*rww%6$HG<lo(FvF7_Xqk3ZYyS|tRSlE{eGX^TVSxi#JZKW2h`+Ay00>RX&N8*iAR4$^Rw~y7aD~+iH<5<x2gU!{r;1mOkG7rp%eSb{;4ML`8iLp{yUM*hf@Xjd^6t^a_&rDhxlv0lm9+&1Fk&m>-!aS@wh-K|4m@L|3wF)P(#t1ZvMVT_c<Yk1n}cWt|UsJng2R)%AbPa3&0x9{9T`npEtHHB>Gf3Ld}L*2K^eP8-NCk!t3gDMPZ3P6Ye}U{C-qF>gT8ipOE$7m<CX7caC|=8aK0mFJ}{}+_1M<8d-g=zLZ~10=R4sd?ud)*PFyXZLnN^B;9>c|GkD?bc+41%ixAFxcM8BLIZtIUA#x<6Zp1x_kC8e3FoRnzqj{MNjRNIPA#C0IxtG{z#V(#3s4~ysh^VUVGDoHF8EqL_-XVCzKiWb9c%kyfxZ5={qEc2W|;$v(ZXhdCB9PV=g_P0v*Ll%cAwtK;J5hHftk!`MId6}NuVt%eTHg0?F$Ar1!DVrf$yQ6n0S1A&K2EvrBC;vsB7`<3Gn11AH_fS9od~x=*b*(c97qr&*7GMxPM9r`l+pf_ag^})Agi%+#sC~2~6{S0vdR3k9|LX#uo}~4*cXh2e$a2?;p?}^hs;KU7wK#`{R+l{5z}YBLy1!3V{=Tp&mmc!V=<Bl2i`6>Yhqpc?o^~LyxT1tNi;|vT=JTaU{Kd$C}zuQqMaHd*XAQ8D)T<N9re(`KC?}{}fUS`f@Nz7|&jWzh(OGH^zIRxgTUf@Ghl2mSk2~mjzkEQd&FeCrsI{i$Z2$_czjO@KX~PWuQLcT){PZs`sslb<meo^LeWAvyDdU-Ui>#BD00DXjA*uZ>PJjki~z~q-c11()b^?k>js0`zm-}7)Q0HW<FEvo5;a;?FGs7T<CMLi&Vp5vTz#+W3`p=%X~WD+2;w2_MHN6QPetq6H2<5N||Q6$kJV8vVN9XL6WzRlGDD@#W2G%$hj-CpJsi$`lk}#>fm-`sf6NC-+=!kef=hXYf0+9H3>Bz*|I17IgxDG4b2=%Js%_0r=lYVXaf>jS>ICU!^Z1Fzt5_Xu4j)9!#BmP3B2ExbYgbb2B4%*(8!~7_Fl{E7vn-Tar(M?Mmvx~Vxe|DsH(s5&jjdA1S^g5{b9#_72nl5`Y*!!>u>w)ON8EGF3%h?g^p8$`Ok!;r!bEu^h;0QIB?%*WX^M~G%A%T&<_niZ8>0>N}+EyKES_Oe_KW^9kmavWLAI8_WCluIz9N<zVfSm*1##eDV-mq5o{$+SIDx2v&}73#G|pTAiczNOMk!1w)(1mmX8=15Xj?8L#Ne3-^H!&50Q*7*dz2OtKaD}z(Ftl+CbF6i$JHqLA&U4`wQ&x_CNw(IMC2fqkr?-@?hrmdC9gzpvgjh0c735XJ@av1wQ#Nnb&M9=hyfz0|RU&EINoD980G+@TmerIp!m-+QLT-R3@vp3q%P#4|EJP^7R8ReW}3mK*ord{ewWJfJY++S_(hT#|-qa1*}F=ztSfNj6<F0GRB=i(?C-j;D596{-f_2SZ{af^M=w@?~zO1;u3#LDhs};l?v_?5=Nr%XB>~{-)iCamJ4cIsHG!&I*1g~0+twvm%PQj+rrx4*lheFwtwrp|HnPpYw{jv4f_muY3g|hDz_Ml7=eFH_ixb820k0?JsR>pZ{PS|Nm5(2C;B%Ue{MxzjIu%Ad`$W_ZRlP7G3;JU+-iUgW=((fw^)@B9~)Z!lSKO&M_I;iggxrygX!!i66No9h|a7RxQWKU#}{tWCkF$a{D8nA--62g2M4;zI8V*+!m|FNFA><z>K_ZF3q*-HDsaR8_FtpmwF2h@Ied*kSHBGk%!QVH&ph&y#JlKIdgi&cv_0h4+jwh5pFyjV0mD*uM_p-~^o<7ZX?Mr7#<CB8`Ja6&w5EsOi5uN!{eBGGgYi%L#%N)Zz?49F&Nwxc)!RdI%PgaB722oepomiZRdljU1|Kaj#@9g6H-^7uI#Vx_XWxcImoY9Dgp)|;x|8zI#g+}Es|oU)^qfi~+Ay8v_DR(6@5FfHGHPLoB<m%$E`V+JYI=5jst%VZx<dbwBAO`tJ%<G7?h<^UA#)!IYu(T(ZVTfalmcY$;AgTbLwHT}H+Fs+6ue%iT2g!B;%W_ee=_=41PbiUU+k9jx>@3)*_o)o*}6FR9a9=bzYl)*TIjc|WDI>PIP6)#0^Nj*4}k+0sgYxILHIMsU=O7(bYD~lqe7`**<onHLilQ!y~Hb0;u-D8K`Cq=^BHE5{8U)|i9XZ5Xk#<mj5D0JO(dM5I*pp1YT|qQYZ}3)wP|jX#OEsWqB@DC5_ur_>80aZhIxG#{$^S<$*!H`D_yNwt-g#S?Vp!M8vOL(N}S~q*}S4v;P30&bTaF1t7FCeK3fB`m9(&TZqrlczuF@gMe9mJ9Zt7=M<$vqnRPoII7gpzy<gy-9ay)<I!D63Nn?oY)uW=aiv8V0zPPGMHL*?5;AiTOYb>oxstEgrt3;Z{Hixg_6vld?OC&9+I;l1%9sb5Om4q`}lNW0+uOU_ls+iBukJ3wFZ_k!N1t*%Ya|^@YcAgF!|AW5_NAug_2EF}N+v7`<=x5pIa7wwUkx)AJne-J&YmomJ>P$;w@1+%fTa8NSAO1}m%h~HP;oq2)0iNq=x1<KiuOiu?Pw-pcaKD@!U&ngsKC0jseCM*oM@JUh8x;I^^kllfPE`ie!E#GZKK>Hl=*yhrv77I$5`5IeR}7qlTC@4#u>2$+C-4ipxWycE3g#$C-p|mjFmNO^I|>SO)h30fn+Z^BAbd3*X<VO&3JS7Edpl%9f=|`x*+zESI>4fz>@rkXJ8&)dhOe*dm!eLi1I2w6`t)b*2l0e`Uhl3(@!9@^zE0>P9OOMTa?2;?=M8N@@YBKJpHhz@Wy!$HrGjqM%&>MzTdCt&izw7#`|$69sVk#(CfT(NPF_eSk^a}A8|f@9J5iK1JV81s4ka$3zb9B`_~Q<%7=v|dXrEnjZ5{qOsh^;grBVWaFN}Icw1Y5Mzz?;`^zT|3g$8uAsd8Gc$vUa52eh)z(U!Jfw_8CgOU>6|UH^b1!tUH|CBJ-29*c)x<;DGmTQaUEH#K{c-{eQ#mcc3a>1paWnBP&!;7VsFzr`h0zUTK_*$=MCva&;Q87B?Z@~d@Yw>q&4C4GcIU9@|@kAqwE#i>TH?~tiqW!K#YsUcpw!wxm+uPG9I&L0;AyQ{Oq@7z|BHoAsv_Y7{DEGP8}E51@Q+XB3DTku<0=z<AQ??SuJDu3Y@*f1Z>e;{RyAitJ@_1Zyk`z$kBF-dCEhZSs$9Mv<@nrzzK?!s~}tg_{X47<o|D0&;cImh<N2UY#eb&@;MReqEC`am9OL+vR~WG;W51pZp1lPr-vkT*Io{QD1^p<sL2^S{}NTkL);n*#4fu`}e*e>AcFsNYhvkLi|wzXy9&o@-zDxS8Fvjyl@T=`AwSHTw>CZtC}tIx_kCRQMI`ZGZBUtq^r&`&nL)_MS;0bSdna)E)Ny3(Kut@b9o^Qqx19A%;B-OaR@rW_Ed5<ILJl8$sqbA?J7;U(|lkdH6|nc5sKiC65oq)k^wZ9$NLgZ5kS$5hjf3NBI;eWC!bvKD2}Eiuw=!J6|NQn~F_|R;2Jlybt_n1F4T=a$AF+39n7>cBHm{)9a!40qQ{Lt-^Ia_<fHLH0&wo5q&}L{NJ8QmDk30k`=sSwfsJEaZG0R!s_`;RPuda5>i|i`n{3y@yV~qr|&hJFJ(34GSzTbGQzDL$zqT7CVgu5rT&7dCxX%Y*{|$uyzs7kqtPJIQ&Keaxn2*}`4i`AYpJ2O^45y_ToB%0UqH0espINo%RV;Rp9y|mhkEGBOj~+~cGb6rFv|D-qGj-Zz~JcvOHniP!8H5}Gb<bV>EKlod@C-K{*1$4(KA-nl8~!PGukp7uO8%aFnE83>~+D4`R)D(Ty_Jh-V9Z55W1&X;LurCUYA0MWAz+qa;W{{U*O64{0W$KfOmnl_=WhtH257mPpqN8;eTNV_oJt^=%XTjq^}fM<VOTz1R5~@NejC#x|SsV-rBKyQ6a*&kY`kCtN~-hf}dWYmVrPk|4rb$H%sU{qiBP@1-^%Y7m!+lPwVb*4R3uzjyVTwm4KAf`quE^9e*THDNvC7cFZRV^b16YxZ3Xugam%4Lh9i%E&KzLMR(@)lF^>}7Ji%W!WdfvMFK@w(}k?@IbSU>%(hWyi|OoY_;+sGYTwaEi&5flY^UWyDJq12yG3nO=7@H&+xCNBtC#43sd(gaju}PrUdA!Wd{R<dUgi<J2b<p~3(WCjZG=xvA6$hEBl`G(+P;eZM51m>Li^G0(1+&#<LT{UJxnEBVefYPmzvJ!w^5pjdd~!ze?=CV?Bn@VHlA~J!OiFT!sL(zsNEEwjqZBx+XQ0yG=ZP|JJMhb-`2KUFsWH!kgsF=tP4K;#4fSctpm?|OdlmM*FW=h0vGxH#K0v|XYi?0Pkz=W5W&X_RHuI*umdNU(X~LnK+=e_NrfSS`sjD_z#oB<zG+~XPpictgR-2fs9&Pj>^a<fiyhuiO1a<*`ILeAewOY;mrhv$GRNPV61ONrCs)OJlR@<5e1X6=zm;k~Mz*R!{yOSc2XX~cLf30aeJuj_1C#v1zym*k%6_R~<nWiKz?av-4=a5}-__?QPjv}=@aOd%z8sy*@d}ElPSw?S9p$d;A+JeO&s<u~BmE_nj#JV4xaSDE`?db<;={dR-|19TI%*&3#xY|xu6Dpf#*+vF_K8H6gxtRrG6;JUqYpI`EBsp^-l+HG?2c2d7XCe)m8GAK4ze@UJVT#w-C;VPN502*!oCl-w`|tE@+(J;g7&+^38P6U9ul5_qjiG+W?K%6@28RjMp~Ni@5KtxHTCSZbc3jW(VaRy{FDCQaeOzb_;2<h><&zH7;m;crCZNKO5^<n)GT;c{8tpHIdu}lSGH=@b|rrZ<+<Q<P^(k@Lw#?x!oR_wFzPmdc{!~OBlbfB>%z}7B!1|3eT>sTQMSnTH;h$PI_bJ_-k2t5;f>Ux?{hBJ5A1(BW--MktG6ZgkW>(jY8*)werCT$+YLzLfbVGiQLQXe1+K2Ir?rZWmE(F=+6KRg12@kP$5ulbwpurt$M`!nz0J4%@`<F;MiSta$+V4@vVQRBdrhIEaq=#@8?OuFsBY|I!tn1fd8aW^ir}~QKzFd#nsByhqi1!LZG!|J(|Ln@<o{rshSZE&J6yR@=o;3v+V+rI`wf@7?hE+jbk<${h$4L^+1~R-tr;BkNZM<F{o11Q&_%;Rnli@$Fxv-x5dMux(L-t3`IdCvFq`3TStZ>DldRR(czf8ruj%?x_t-t=o;dvdjep;_i4s~f(S2Wfbqt(v531<m@A&$DmH#<#*sl!a2=sy6o|4qx`Obl}_QogiHPNVNc;)YC-7_4mG&6Y3{$Ga1|MFFR-oO^}`$ww_L$vaL`r_2k5OPWIyEqPUHNX2Z9J3j2O6w1!CExh0WcL+;?15xHVPKX2<eLTV2FCk&B<MZl-xBzLWq%x<Yrtw;Vzjd;;VfT|F=hr*22zs3hLX!SqxWra_6@evU6q1zPwGJrWu%7=lt(g@wP^|0_J#J(!A8a9C!H7mofsqJfS#29+uMCPq&jupSTAY~IP<h#mS4#n?Kw*^`$&Hjg}{2tVyG_cdsB~!*cbX)rZVbOeM|z15qwt%Z&g_IPtD2RhS9Po-_F7pf5cDw(v_F2g+8P&Z!u2r4a|=IjUA;&{<H-6VLAVgUB?Ui;A^q?=TZMv;Enk}x&Nat$CjKr2vS+Ed2J~9^q5qH{3_ca$l$USg*+EoPw4iRguNYcL_#bwNjaEjZ*WzwsEW$|6x3G4Zjv=xz|{Y*x$}<yseJ!9=f1A%*eiSQEy+kKt0*JI*Gyy-5weBI%qBBCJ1cuDSs@}bGZ7(sWmmuFd7ty`j~~B(`s?>ckB8px^EvNx?)$o4<DC1t?r@!62`xe#q{b;d;!f8ak>YyFwy1u2qkAB6Wd>)M!hN-1r2CK^mvkOun}FG>rTg`!E2u>!PTUM$YA>@l(aY;H@!vT99rO&D5$h{b*rf`34SB`gCa;*Ag0r6PZE}C{7n{8zZkd<L?Tz}1jQ29QweG%G)#a6M-E7G#1zc|V+9d?lZ{X3F$W51qb8PlXxvy~YE4+g)l`G^naQsYn+bxsCa!WeP1n(P{-feS*Wue^j@=Fz$&fCx5?d007ME$W>du83eSOra$s6Y0Lu8bUto~5k8UnG&wy_{~9OXFIgCBy#M54;auwpaztfT%zAw{D%hDPhHKarE4$QYh9Z_8Bx=HeKd+h~d*G5>ubZUO3@*`B7`=47Xg8$uh~H<Mp;nt1n3=?&+Xc+O0s>@A7WAe6d=Ym-*ckvM2hjb>3k<{Uz3WGYcM}Eo1wQD<vyjJlXkA<w6Qs8C&6&K6*x!5DcFzm!u|6x;L(5zfAPj$12B)aRq5zC28q4yZ^{HDB(f!YSf?Yk(V2c4m++_Cub+S^xjV9YrmHpW-jiE%2#feSJ9ni{JXf?QD2b~uB;r4{%R#$kW{|)%DCh1IXJwjoadOgB$FG=QElC7Vm9n6a?$-J-6hDNC1~9bab^Fmf@YkT56_&-wRd$Gw-t;?N`9+Ytb*nXc@1t`N_2lO?||vq^$RV}n2eYEUOQs4xm)a}M14i7a(u^F1<gSjf(E?JnSxc^De%Pi;K$Wm!FOEMe`JTeplh|VG}5Wu^Rqe`U-CZO)f)!6sHLRJKP$$E%97x%Nv!sx823_8H@M@H97hn;JIsMo)<j-!6|t9>Sb1JoX<~A|HlrBylN>`v&qu#F_`RRp1RH;nEU^9<?MCKaig|}!xZtJM82nfk^)#4Ej7?DGH{N74OXxJs05|8i@V&!TmlzfD-&Mh_w2x#UPj-1F-4f#PfOpU3W$q5Sa<a-LgLR+h7iY*G?|1iVw5!q6F6f8&?<#0Ed#7A^7~vhx^E^&x0M7gq6w13qaEIuvbQW@NNVJl$o%>SOy6nV!P=}OEj*%Aybe^nq!M+iRq!#)iTnGF36V73%p_wA`My%7+csyZH&zneJz=eIln8XFgA781PB$ju{`OLG?G7n925ycj)=w6De+o?;esP&aGu<&So1Y;kP`<hvU{3_tKxaZLVx#7MJZYR;dTPn(AsY|@i4Ahl-Q3ks=iNq4xhM8LBcEsw7Unh>5>MlW_g9;14`4MtNmgA#~;&2|n!be^f&R-A&%B1hRp#OVG#-gY$LJ@rvtt71Gx^n(-=bFjxFic_I%Akjn_mumUxyvOJ-8%0XcM>#h%y?fV?(0ad*y_Hp&(bUq@^80@V|KY5uA{3iKe_EvNs^(vOGrcar5nTD71YIY(j7(9g-Wj`cQRYjqtiDL9djh7u88$SeSGhaDLA|TuI{_<a^rFr5`#P8h2E}(>?3Di<$A_~)!kr}CDH)ZxD7@5i*$-=&FV@^?pe5=++fQZc)kcZJ}Xv1(_3b{i|!=I-c#c;swIi7up(o*Y(^QLaOb6^{DPO<i&pIN#J+RYiQ8`_^bRv+yIz*WE~f<jZYFWA)r@L#?knigI+@&D6m>wI?>3U*Vdu$&L}xviGvJpI=%LxsGuThi9-rwxGW-ubYVh9VoSfD!x(yY#(B39bztSOY4tz0>h@MC;7t#Mbp+4oZOUC)bI^UN-t^P8?OCMC4y4K*~Qny(0NoF??PHFE}{!_iU21QXj>dy2W(KeF%>g5VaclcqEyaZ-0k*37vAR_CQ3u;3K;2)~O6F)QGW6?;PWgmC@?^gF+^;(ga!Aine%ztvmr6Ir7FIGWwPNqsfJXkKGVnehVb2^!D7p7haX3TcKyPu=gEJNK5@II)ZNgm-wFY+|GhVNnTh}x_Fa&=$OVXOu?Us^Y64Y+AGv0X<uX(?P#Ra>f`TY9T34LS3>x?3yTblHhtni;E^%1Z>4wmBS=&e9TZ`K%@99v;12`UKogX78Z9EBJq?_!TW&S@fbV)<QM`&v2G2-U*^F);P9-bNr1z=p)m?`XxBZakf|R{rZO&Po}!~;FwRIelLHxxS&BoM&Ouy9#yE#A-_^barn2(r4`}g!QeqJIU(cpp8QT6wIn9{>Q-3pO7vFx7deLi{g(NgZME<+b3l)k<nIRVZZR73IpT1=RE4LCXdkqH__qBImx?$Hy9$&8$NQ6~T_jl5z7wRpBDgSI+i8Aln<T~S4gyJUKH=HdtFj%(y#Wm$R4mr8gTziUvf>XoH<ukkua<tos;V7wKx@N;r8&>*_=4%ocX2#QdOTV_zn``Auh>iI;RVqf)e*WJJ>MS9dmo=1A0K|l<<m0w`Jl5<a&4|TqCU5mT|&4r#EqAv4O}@Ywk9?WV^_$=qUYn`^gH3p>*);KVOa6>_&SIE?wXWi>|5bMOG<0~7_~i8A8KdZKz}=>+pH3i@G7o2T+j9aGyat%@UpqJULH3M-TN*4n+k=v9ju@0910@r1-H>V=ZZzV9CQ<H>N3I0#bh<Syg%3l4z8T$GBSUU_%>g(D?|>o+KQ+mV*;OCL{}d`;r-%jz~*`2-Y)KZu-68tyNIg}SI<5LfAz%quK|bNaT8GQNzviC;peC1sN_K>Op%4LH;;+Yh0pz;UC@UGJ0yw^cNdL%5nOfkiNP{5fY=G&JkDVRo@3mvX)DX91+29uiuE>0O4P-%k@6+(`hs-TGq|tC+S+#LA}eCOWt3ivI`ABjyP8oKdVAdSsF^BoaWU6QdUKD#ebtALTBD2C=nI+~P9E!;$S!$JyMiej-6_`w_52>#-km5tNOaX=#G4U~*JYQ!r&aK4U!yTzNBt=o`mB}%@6_d!9;m&!l3Uxl1&qt%Z+z;3bQ|3yyg_d=_Y^w#wl~H3F)y=2;-TAnfpV!p=f7a(ocf(CfRo}#0>;iG>Mp<?<MgOZazQnId~m8n)Q$f(sw}0Jm44D5t&zw^=sI*!6%F6RK0}uE)^qM2djBrG8JuUV9+#8g+fl6v2RF41I?M7{3tacF(Np~`a+!Q+=kB?oU`%OHd6W#+czOxll0aVse_BVC$Ya2rLOMXNGZ)D~+h)2C#eY?vL*=)M&?cMok&0l>LYb!Z8L_SU_>-lPu|2KEFjoD+xq_f)YdGM2I|C-(jNTxarm>EZhpmg_p03ATP_1_vzCNp+(PiH=!+~aNs4LLLA#SwczD`M4<MW+d)g(l9;AgACf=$qM>+$3->U=O_xE|JJR@I*MSK3USYQ?OtUA7i}I?L;~w4e*wHq`$Ct#03dZ1M2gSMl@*aOJ;pjvW3Rn<L+8Qay;0SZB8-r<Kyt-eNLy720Zr<RjYKx^>LgR@C)qc{6$go`WbI;u?dQuWARkkQ`n}wr!9KFmU~U_FR}7>&AarmPHlTkL$zaD6hV7{wmnG2M&2FS$#%cCm+*sXW>3s&D;pt>AsAuVqNMkGrRx)J3-y_QsL{e$~cg(t(zZvL;t^>RAVA_hYP#aEq0gisL#qqd5IiM2v-;9d~?ZS+&+G;yk@f1I>oYDlGxLpt6Ikn@|&ZHm@@8NS%f1zFYm#mr^(Y#!Jppxh;d9vbXT<>aa(KUh6_8cA8{!)gWQih(o5=Qco#vP6hU7-_l1`jS8&&R5o`#1nLY(#u5{UPnelWivvbo;;Fz^8fvX0-ZgZ=NiK|{MFyJLrS;wf8#z9o{dr|+5%2E&HkMD9Y0(oR2qcIyr=Sy1D;!`>tRXc@@I|+jhbzk9;!e<VbTzYiyBrgpvJcD}&HrVLazz|7XXZH*mY#LnnDx<k1*pE?~L>1N*P(G97vRB_Fk~(fYoSBZyAIh~&XM_f!*EdVp$*=&Z_cf#3kqpC==uJ5UzBR?kR6&uwC2i5_OBwTpnnyp<5*AjDS0=K9_uE_05|d>ksGgX6+Q`gKL(8whFQ<A!$BDVID)n&Rz(gphw>fGi%sdgqS%L$K4}%1if|K+FcM&J5^SuF@^+EZSf|;9ZXIrC#$bb~!5zK|gE{gAde1+sim;9e9_0rN&2TFf09;21a)pQl3PEd(l2gb0zn~LKKdt)witN7O<VrGmM;I8}2-(H(o*N*w_i)eR}YHk_xJJFqR`=V9ck5~H7fR8H3a>jNRzO_1;HWB|jR+BNiS;(74AY(3+>QpJK^N8+GVDsH_lK6S#YP$){mj!zbNL9DgeJJDIF}Fts##T_LAg&ff{VIop$Y-U1`<$p4>Gr#wIEBjk11|r#n}#D4GHgAJoKxEbYs2sitHI;5a*K@0%JnS5ON`T$`0n-O)gu|EcNxJgXv1(N;aHi2DxFP^53%!-5H?!wf>jP%rIdcH)o|m}!J7Z*H(G+ceJ!dqsYqO`iPlvHeZSA4aSMUaIf<WAHiKhQSxRO!7x}nY2U|`{;19Fz%xog7Z(FULe?#N=<t^w!HZ@xJH5P|_DyZ&deiz{1*Kv-A*3){DGv`62VD;b+@<>ytkiTFysxU)r2hs$R9_5o0y>yEh3*&GFnUX)+IWz_LQePaNHx+*H9{Bv<-p+r6ho{h%@hyB?@lft?m&d`nP1cUc+^qB5R>_5{Esx{Kgj;ICzZ>BLDln=wqndq%ecPaegSE=FWDr^D$&}cNo9nU;H<r)_=~(>0JbY?#?j!uG_$YxH+~<36Q-55^aczzF?8|Hy=9{qp;cgK8vSuKns@Ow4ZSR7CpD-@(+HR}tKhXGo6}u{dx4nTQ_|-b-AluH>)rYmq+DLoDpKqV}Px(!?qwUiUcEalUEA=Qi-^)!!3(mpAPSyCJa4mAJ0&|rYHCQUz9rB^eq^+XPuGP^U<3X{YCh=)z_7z(QK4-Daj8|c63(k(Qr!A%bIrq|w2zk%;SQY=FCh)7;X&0CChZWXUq&G_C@fDKK5>ewpqN7@yOj)g4q@j1#>*Q{D#c}mLTyMGKu9G`yq_pepIz|2T`hkqW%KSU1)1ZQ*p`7umlM~h4XRdFwn`d!y=WXfbHiN0*{(5-={0iPC!OZAly^6mc#d*f?S$|E%9d|@OrC?O=!supUUG`rtqjrlN{ag6%`TSNr=YcI#T+kg$@d$6?ojaodPryAPZlsCzO--O3&|jlvw*D>!!Rj|;lsiC#Hk3DXAHROW%|r_*co0^^w?mnET3y%ab7bWmEr~A(o|ookF4EXsG{B=LRQfYNYK&}h8*UdRi51n4&=Ps%v!JIdYQH@0W(avQ9Jk#7&l>hyP8FaQ9&#dQ?hM*&l}`ANUittmNoF76m@eT$>f#YzWON!u9W|@Nv%hK)n`mkL?fMh(9IWu~9<7~gi&oqK(@)a`#KTX-#x*@;b*&ECZ>xl>7U#+dy)GNPQXp9c_o?e4zqvEGnzC-Ddmnz@0}h3~OfS1TG8q1-gKqmE*6X1NV_q{>QMgauMJpa=eowo(=%$2Rd$<?vN5n*Yt*e`GpI7BiE%Prm_ET;EN@cLy1+$eVA6MYCPP<vL>czOx)6^=A)!C>DX}cUn@zi(QV*9tpl?M{;TQQI0_n|3@!kCw1oh4>~Y(>eXOQ`6yXsQ-)alqFNbT1zD7x{y4OW;F`kZXUUg2OHlKgub6DN^Ryv;sQ(Zx_5XONJ+lXA{YtE6jJ$jiiqrVdU@YFV@6Hf%BpvivBJs@I{v-=*!(!x8jwra!g}uq<ff`Wz6(X*4AqKN5PWK%-WZh%pc~zWL5p))>3*A4gFw|PIg-2TS1gpurB2;*JFNTd)41*JMk1n^`17ilib&9)=)omeb7LC(FwgZv%IVy;yuz4O%J3d(Hiy&&Klb-KIF=-;POUkO#XJ@nA*f)dye^yF>b&}lm>H}N0mYKK;et}yv?vI{*QVR#h4oW92Rj(KUoTfKF%p0$_PCWt>IiRSK!UsawGQs_7#}0xxQmRld1Ljt+M2Mi>S)40nvX)-?X(>!au5)tgvm8a_IJw+Lv#R>kn4V0)<f4KGc=^g}q_L{WW$(4_FIZW7+(vel=_0e_`cgeSItNSqXCIXUkxjZLy{E$JlQ+)BnrP`px~-y2EnWc6-ME%8ze_{2F%I`PxB(H9<js&D6EzSAe2J^fXB9*#-N+nn{1~B<%RNS}uSRiDG#@636wWCABzyAH3!@9fc>#Xm??VF8%|%pl7VB?XV*LBEO-v_7_`K@@_r(a}I=9Cg=5zbc4k@*>$|(-}aW3^|zo2H|d`eJ|p@~GFTq{(K~};y?{@;EZxYEANlvE<Xdx8VxMTg(VlLGTy;x9#m{xWQ_YC>?jtwBoP*%mZCqP(Q2dyDj7LtO=fR<7_Pd@2E83IE`H96kd@>goHbSnu3EW?>Z)pmB<_Wvx>?hw#MmV1V4bwz+xo-HO;3@T3JtN1pp1zNV>WM2&qqqKfmmNIs4YlZ7+RBz_CD|kI#@=^d<Lc_#F|a=kx$=-mE^H@ttG#MXv;iKeye+_q9?|ob?_WOqYK=>}6+Qd9;c}xaC&!*Gr$r6sxA2Md8J7@c7C!qb22*sENs<q3oE3#%!lvp7OODg;i5h7_7JN!hm_Nw6XnQ!lj%~D;{44qh-@V11#bsQ>o1a1nH`VrXUj~ECAEI@7+EM-1%9Bl{Ie$&`UnzS>#_LRUb#)YH9o+86xQcZe>|6Lfx^)?UeMGyGJHLXF8?;8$U$iK0beO&&!9LU9fJ_&)9j^YY&Sma)Fykf3_hY)zUVg&UxrwlIuud^^>^zmY|52L5hH)SD;GOnX*FSEVxaV<N(xzKxzl%<@?@-+f0~{f$PH4qo{Bg<&bOUTtoH5y}tL%Au4MlZYU$9x^<yP=6z4e#dc>PPDN7hK&90KhhXl88$#w4{raKX!Uk-cK0!QrlcJ}c>WvkKtB0Wfa8J@4;?88cfpTV@&2K^JU}AJ;$cxAfQPF3W2>nd2pXA~L#`jgVkn+B9_4c*~Ev=z*FHDuYshXgQgy5B-~#o%<St1D|c#{jNF#E!rJS|J34GO-t>AVg3#Bv7yC9M-Q=PejNXt-@>nBHT(<qoIlOa6mPek@H6|t8k=r7fB~j{JDtF2BnK@M`2*~TjpH1L{kQzLw5x5=fp){%_;d9Ld{E1^k)!CWE1<wxms<15N0J(@x{K3E61kgG<ZlHsxi5J0G|bgjS}>>GQ7#QNEysKiya(ZPwTiJ0-eK)+V}09hf+O=SkAGOtF*1AIHJJ4;X-9sQB%XW7<JG}A(BAzb$I%MTT_o+n!eEVLBl4oJc8BMbyiI3s!{+_}TPYb^_0h@>F)Dwkk6QjY=x`3>f1v?qU9gtq;2f@K2pPYg%&hJo#93am{&tW&S?9N8rh_h0!5fptd{)ChqxbDOD`mSt_a%(}w|;s*PQ1SU0X=Kw><ldVy`Re}`E6{m`w{hZOy1-^@=Ig%{o~zZGQv2$CG309g7{k?|Bja*#=1!q<i0XlqgbB4sJl^*%fN_DmeD-Fzg1#{=ab>Lv@LpImmU<~%i<<`*-=yZWx96&wVf^232LT`BO9YV7Z&q*I*`0NDEQEORw}sEZc}Wx+mx~X&$;wVnc&jl67RXn|GZy*e9wj1-gcMP9dxhCcaqq>EOnmn9Q&@9RT@Mq7J^;F2Jy>3#8w|<lk;HJ)4EVr@ckat#QTigAzW=~EgpM^81^MzDqB#uV_jyPd2(qYWl;L_w1D1;t=+AR#_xrHNok+!YJA{p8ggYJ@(jF;y)(_pXQ^zCe2wyWyf5)M`BH-wNl9&}U64dpMCW+hTvpWTD<E8ERB3Z}#I=*-Qd8zjGu?#(DW+*%X*^80&tnre2@E~!+Jn3;<Qw?}cY6e8tS8%1rVBu!A2r<3dn0#O9h3;Nz65$<fZq1fNYiMyreOE6X-{~+{IY8;bKC&DXKNkmw#h!1Ea+q^TU=_!Fds8CU4nX_Ba#_ruBg8e3Dq<=?71}>!`a;X-?Gvbk-Z$>34MKBe&Cqo(ha}fSiXck!~I5&!~d;xJ&ZdYN6-jAn>1Kw!`zPsWdfff%*J>ec@JWEC~jl7y-DmX(1cNyL{Mo`it7wkl%zuORpPJb6F)w9lTRDSEL6dZn%!nIkHKh!RnNshfx&tOr4g){m@30G9a?Uvmge|oI)u2~f_rO%V$1<|tcX_JP0+b$#g(!B+}CIUo5wG|X~Vha?98T5My2-KSsnivnEZl`hw)}wR{!G|rzDAW#K@v!QB(6|8_Ft`E&}C7qETkTM^~+#O_!Cp{ctqyNj57-1O@vrexe6({D10IviHMaXFJ=()&7Q-e-Etw34Cjg0?6V|#w*wNr=WgE=zSRt0`{}(lGa|(&)}^gX0UfEKSY3|a!<=gYufW@9c!(lyd^HFTj2`E))Boy9<6l$k#EV+;ZlWY5BguFbLDWG;rflHZZdK5?>a#xaD}9^dr=lkA+-HmS<dgBlFB%<)OfVQ<j;7mhXY^h!abg*yW?_}D6B0(cb0i@$`7)Y>#qjNG|}03yZ`Pizd5#x$4X{xl9gt5#t@lvz_Kamv|#_fB5-i96WMIgE4>PHJJB+M;U#Sk$oHu^e>vDF_GPTI!F)cOghwfFy|{{$DF6GYk$8Sn@c9SJNDL3wf;QGt_-)X{tM#&%L>js@IJTtPh&-L)9`D0h*Y%dw(R-q4?wFkZmz|)BGY?a7y2quSj&}!O+a8icKhj&^nrC4RLLawKPPwo<)Avp^fgJbxxNErO<8F!EM&Gu^nLcof<fO~XZ-%Q`Zab%=z^-O`2FEZQYz+3hnj}}4vCNG2IFRBbcqN)A_QpP39r1WY;d%ELu@m-b?~S8B^@P1YS`y*sqK*^W<d&w^uI_I)Uj78<pG9|prFzZ1g<dWz{pBOg2Xc-=`z_FNQ3tu4=$vjE?B#u3o|B$9@`w2DHkzH|E93VU%dDvSL&55CIGJj2Z+9JRKj^=k<-_i(1Tpj;x!W5hc3dt7HETGBul1t{=Q{>U80@*Poza1RgChrHYo+Qj6Cc`P+*xG{YP;WJR?ni8!)^&nbO9RRGrMn{{oLq-E><h(gBLleALXHDdP3#GDmlja!`Sdao;S3y`wgdZ-4&PYT;V66!DaY2xt5ZT;qdSsVn1d!d-NXGX?h~&1pNDuTpq+YhdW*smd`-%kKpE|;B*Z;^n{ASPBK7)^$_>9izNZOp7dVto+P(+`V>C@zSTf$P1E(T@^KisD=c$PPU_p5m#le{v#pjz5r18in>tW`MQQJ_53~oU=Sv4ry;W>Z!xiJTWR>(FzfR!}!~OMMBl3?%{n<9a7fJ1|1W$AyXluJ<A2Wk{!P9qbk5#gXIDq9g!O!TU8gUUHgQ`vVt6xF$o)Xkoj|iUhf?6f4mG%c!23lND^eO)%Yv`Z0<eCfZSir_ua{qlDX-l<btg7o8*PwoDjyYw&;LomG5$k5P{A+f|uj^N|a{gh<?T_#i#rxWJ`HB7CiI5hsOlP}|S{ulH#o_uN^8eedKj+xySMn<{rpp-PQ`W%$T(=WvE6D5yvIDQOO`DQOD?r1Bx>L*O1g(wUpKAr|J)HNUsB7W|IZF=Afg{&&%p|QvEYG$4mQQC8`+ZTc3vnm;{jczVK~+mnJ8$p$DJ_Tpp4FF*x<BfP@x9#96#BTMUm*vHgmcW@4;DwCwO3GXB{Zn@A4F^})LE9@o<@(9XEyfWgkH0!{iSgJY<q$1`pdfenQ=EA&4{LqF#Zm{$;!x%wxD-zf3W%i8hMO$^Zx|1)B20-PkhT6zMtWrMco9ey9e`GcU)3-zmYX%G#kQo`TYz2%YMFi3;jo$7)74Q@8sX~t66(oRuQR+GN{3CRkoFKA+}$|75H#3uJTuWc_B3V0@(>Jh1H9Xq!7GZolJfk=FM-H@fH>Q?O<&&J8WrD+b{Y*+1Gv<zYtD-gC+Jm`?vg=w#>h6BZ=%dk#e{z1>xmyVW@TZ)KBdd{|jb1o_|`*%4-IgJFcIfENi9Bz25GUH^_Oxb84@!lyW0r&#96G^_Ne>Rd5fy?D96~Jez!f#r2c{u0K3JS+anKrO1vEnq1>aKgq4{$_g2YcT8rZ(K(E>egNZEx43*#L$7+t<t?=G7)hZu-EjFFowr?zpql?gJ*C!1!5TW(4BqJt<~7$(-A4JI-zvs$6$UrnfM>_T2VwWczOoNR5Uyz-FO%T5kR4Jowk_4kK-i>*>_T5>169UwZTpDgmHgK48m`mJh+6t8ddD$Jr-LbdVm+VxlVzR3x=dF830*GlO1yvS^(v9|qx7Pe7+y{b8zs|s{tsTR?Rvq>6JyV=zd&!Cc7<b|-d9LGa_U*lfrgyLxUAGWsGszaa(KL=u&As14=;Zn<K>T0nO*dzysU98>@V8OEr6H96<j-Fyxf&58Y+3g!`F3~3?WbR%S3*suk2)e!u0_Cna3Q_N(>=J8fsRQ{PQ|o4l_IDwWzJsuJW@?Ku5&~qr*OCWzeB}qbk3Zx)l}p0ePGR#=aIiPkIoiDf7}0)XZ-e>}AX6FSM)T|Fa|NYs}d=98iy7?=jiJoTh<=hvC<cb48m_Xg8y3opj{wGT5aP$Uj!U#CzAqt#v>d2EA><&L?xwIlF@0%$TuoebnRcq*BM~>(imC6Zn&KDR_EQ`!bvF+gj`5@3%Gn3;qz;=e|xd@q7C}Yh3uUQLKkiJ6O4eJw*3b)8^o4OQPm^`y;}rTin-sniyogWtFu9Sx{Avk?;Gsn)CJs$83gY3fq2r%HFo;{C&3CFXiV21J|Mm+WA-gsrD5(zDrJP6|_WM`-yyQ$!Pq_*?z_Y%(Ld4W3FGoF94>DiTc}g)p_=<Zuic)vgohoD4{B@pA3uj2>J_F+l^ib`(jmc9c5lr$u-LDmV@r93%aum!2M6bS6$ck+K%iSj5kcjyoEi29$#fz$~BZ(QK!%^+)?7WucRc-@1u(1SyQcq{u$_&%lW8N=w6plQ;4GEgMM1K@Pn!Gazn}71VrgI@;NPYJKi!_B4&SfR9!WYEI3IdTn9_equ7$7mAd0qf)(%AG_$@N?5PcEHwT~lfRD}5D6ji}Y9jFWh6H$WTbpy9&bYgsx|=B6K?IJm8nDo4KegWs#yd!^|6*_ZYxG2b39by|RvE4<ub;Ue@TaxV|8;dA&h!lI|1>Q8saq<)@m<gtXpc*Pt85ypSigW1_zRs@hgd&?cl{kC?7$UX&^=cD37OK=4U`|Ez0|ik5B>2KntU!<*b#mk#*E+5C16F8s6X3XS5!;N{{UMCDbx')))
TERNARY=[0, 1, 3, 4, 9, 10, 12, 13, 27, 28, 30, 31, 36, 37, 39, 40, 81, 82, 84, 85, 90, 91, 93, 94, 108, 109, 111, 112, 117, 118, 120, 121, 243, 244, 246, 247, 252, 253, 255, 256, 270, 271, 273, 274, 279, 280, 282, 283, 324, 325, 327, 328, 333, 334, 336, 337, 351, 352, 354, 355, 360, 361, 363, 364, 729, 730, 732, 733, 738, 739, 741, 742, 756, 757, 759, 760, 765, 766, 768, 769, 810, 811, 813, 814, 819, 820, 822, 823, 837, 838, 840, 841, 846, 847, 849, 850, 972, 973, 975, 976, 981, 982, 984, 985, 999, 1000, 1002, 1003, 1008, 1009, 1011, 1012, 1053, 1054, 1056, 1057, 1062, 1063, 1065, 1066, 1080, 1081, 1083, 1084, 1089, 1090, 1092, 1093, 2187, 2188, 2190, 2191, 2196, 2197, 2199, 2200, 2214, 2215, 2217, 2218, 2223, 2224, 2226, 2227, 2268, 2269, 2271, 2272, 2277, 2278, 2280, 2281, 2295, 2296, 2298, 2299, 2304, 2305, 2307, 2308, 2430, 2431, 2433, 2434, 2439, 2440, 2442, 2443, 2457, 2458, 2460, 2461, 2466, 2467, 2469, 2470, 2511, 2512, 2514, 2515, 2520, 2521, 2523, 2524, 2538, 2539, 2541, 2542, 2547, 2548, 2550, 2551, 2916, 2917, 2919, 2920, 2925, 2926, 2928, 2929, 2943, 2944, 2946, 2947, 2952, 2953, 2955, 2956, 2997, 2998, 3000, 3001, 3006, 3007, 3009, 3010, 3024, 3025, 3027, 3028, 3033, 3034, 3036, 3037, 3159, 3160, 3162, 3163, 3168, 3169, 3171, 3172, 3186, 3187, 3189, 3190, 3195, 3196, 3198, 3199, 3240, 3241, 3243, 3244, 3249, 3250, 3252, 3253, 3267, 3268, 3270, 3271, 3276, 3277, 3279, 3280, 6561, 6562, 6564, 6565, 6570, 6571, 6573, 6574, 6588, 6589, 6591, 6592, 6597, 6598, 6600, 6601, 6642, 6643, 6645, 6646, 6651, 6652, 6654, 6655, 6669, 6670, 6672, 6673, 6678, 6679, 6681, 6682, 6804, 6805, 6807, 6808, 6813, 6814, 6816, 6817, 6831, 6832, 6834, 6835, 6840, 6841, 6843, 6844, 6885, 6886, 6888, 6889, 6894, 6895, 6897, 6898, 6912, 6913, 6915, 6916, 6921, 6922, 6924, 6925, 7290, 7291, 7293, 7294, 7299, 7300, 7302, 7303, 7317, 7318, 7320, 7321, 7326, 7327, 7329, 7330, 7371, 7372, 7374, 7375, 7380, 7381, 7383, 7384, 7398, 7399, 7401, 7402, 7407, 7408, 7410, 7411, 7533, 7534, 7536, 7537, 7542, 7543, 7545, 7546, 7560, 7561, 7563, 7564, 7569, 7570, 7572, 7573, 7614, 7615, 7617, 7618, 7623, 7624, 7626, 7627, 7641, 7642, 7644, 7645, 7650, 7651, 7653, 7654, 8748, 8749, 8751, 8752, 8757, 8758, 8760, 8761, 8775, 8776, 8778, 8779, 8784, 8785, 8787, 8788, 8829, 8830, 8832, 8833, 8838, 8839, 8841, 8842, 8856, 8857, 8859, 8860, 8865, 8866, 8868, 8869, 8991, 8992, 8994, 8995, 9000, 9001, 9003, 9004, 9018, 9019, 9021, 9022, 9027, 9028, 9030, 9031, 9072, 9073, 9075, 9076, 9081, 9082, 9084, 9085, 9099, 9100, 9102, 9103, 9108, 9109, 9111, 9112, 9477, 9478, 9480, 9481, 9486, 9487, 9489, 9490, 9504, 9505, 9507, 9508, 9513, 9514, 9516, 9517, 9558, 9559, 9561, 9562, 9567, 9568, 9570, 9571, 9585, 9586, 9588, 9589, 9594, 9595, 9597, 9598, 9720, 9721, 9723, 9724, 9729, 9730, 9732, 9733, 9747, 9748, 9750, 9751, 9756, 9757, 9759, 9760, 9801, 9802, 9804, 9805, 9810, 9811, 9813, 9814, 9828, 9829, 9831, 9832, 9837, 9838, 9840, 9841]

import math
import heapq
import os
import random
import sys
import time

T0 = time.perf_counter()
TIME_BUDGET = float(os.environ.get("TIME_BUDGET", "1.80"))
FLIP_STEP = int(os.environ.get("FLIP_STEP", "1"))
FLIP_TARGET = int(os.environ.get("FLIP_TARGET", "8"))
FLIP_BUDGET = float(os.environ.get("FLIP_BUDGET", "1.50"))
BASE_FLIP_BUDGET = min(TIME_BUDGET, FLIP_BUDGET + 0.15)
H=int(os.environ.get('H','28'));PARTS=int(os.environ.get('PARTS','2'))
G_=64-H;Z_=G_//PARTS;assert Z_*PARTS==G_ and Z_<=18
EXTRA=int(os.environ.get('EXTRA',str((192-(G_+PARTS)-128)//2*2)))
BW=float(os.environ.get('BW','0.8'));HW=float(os.environ.get('HW','128'))
PAIRMODE = 1
REVERSE = True
FLOW = True
def _mk_custom(h,M):
    base=[2]*7+[4]*6+[6]*6+[8]*6+[10]*3
    c=[base[min(27,(b*28)//h)] for b in range(h)]
    i=h-1
    while sum(c)<M: c[i]+=2; i=(i-1)%h
    i=0
    while sum(c)>M:
        if c[i]>2: c[i]-=2
        i=(i+1)%h
    return sorted(c)
CUSTOM = eval(os.environ['CUSTOM']) if 'CUSTOM' in os.environ else _mk_custom(H,128+EXTRA)

def make_target(Tmask, g):
    n = g + 1
    betw = [0] * n
    p = -1
    for r in range(n):
        if Tmask >> r & 1:
            betw[r] = ((1 << r) - 1) & ~((1 << (p + 1)) - 1)
            p = r
    return betw


def pdist(pos, target, g, lim=99):
    d=0;mx=-1;gap=0
    for x in range(g+1):
        px=pos[x]
        selected=(target>>x)&1
        if px<mx:
            d+=1
        elif selected:
            c=gap&((1<<px)-1)
            if c:
                d+=1
                if x==g and c&(c-1) and c&(1<<pos[g-1]):
                    d+=1
        else:
            gap|=1<<px
        if d>lim:return lim+1
        if selected:
            gap=0
            if px>mx:mx=px
    return d

_PST = [None, None]
def positions(ts):
    if _PST[0] is not ts:
        ps = [0] * len(ts)
        for i, x in enumerate(ts):
            ps[x] = i
        _PST[:] = ts, ps
    return _PST[1]

def dist(s, Tmask, betw, g):
    n = g + 1
    F = 0
    mn = n + 5
    i = n - 1
    while i >= 0:
        x = s[i]
        if mn < x:
            F |= 1 << x
        elif Tmask >> x & 1:
            mn = x
        i -= 1
    D = (F).bit_count()
    seen = 0
    cg = 0
    g1_before_g = False
    seen_g1 = False
    for x in s:
        if (F >> x) & 1:
            if x == g - 1:
                seen_g1 = True
            continue
        if (Tmask >> x) & 1:
            c = seen & betw[x]
            if c:
                D += 1
                if x == g:
                    cg = (c).bit_count()
        if x == g:
            g1_before_g = seen_g1
        elif x == g - 1:
            seen_g1 = True
        seen |= 1 << x
    if cg >= 2 and not (F >> g) & 1 and not (F >> (g - 1)) & 1 and g1_before_g:
        D += 1
    return D


_TGT = {}
from itertools import combinations as _comb
NEARK=int(os.environ.get('NEARK','2'));FULLB=int(os.environ.get('FULLB','9'))
_CTX=[None]
def _hc(ts, m0, free):
    z = len(ts) - 1
    bits = [j for j in range(free.bit_length()) if free >> j & 1]
    seen = {}
    # seen[m] = (値, lim)．値 <= lim なら正確，値 = lim+1 なら「本当の値は lim より大きい」
    def ev(m, lim):
        e = seen.get(m)
        if e is not None and (e[0] <= e[1] or e[1] >= lim):
            return (e[0], (m ^ m0).bit_count())
        d = pdist(positions(ts), m, z, lim)
        seen[m] = (d, lim)
        return (d, (m ^ m0).bit_count())
    starts = [m0, m0 & ~free, m0 | free]
    for st in [starts[int(c)] for c in HCSET]:
        cur = st; cv = ev(cur, 99)
        improved = True
        while improved:
            improved = False
            for j in bits:
                m = cur ^ (1 << j)
                v = ev(m, cv[0])
                if v < cv:
                    cur, cv = m, v; improved = True
    _HCV.clear()
    for m, e in seen.items():
        _HCV[m] = e[0]
    return list(seen)
_HCV = {}
HCSET=os.environ.get('HCSET','12')
def masks_of(m0, free):
    if free.bit_count() <= FULLB:
        base = m0 & ~free; sub = free
        while True:
            yield base | sub
            if sub == 0: return
            sub = (sub - 1) & free
    yield from _hc(_CTX[0], m0, free)


def cdist(ts, Tmask, g):
    return pdist(positions(ts), Tmask, g)


def visible(s, g):
    out = []
    mx = -1
    seen_g1 = False
    for x in s:
        if x > mx:
            mx = x
            if x < g:
                out.append(x)
            elif not seen_g1:
                out.append(x)
        if x == g - 1:
            seen_g1 = True
    return out


def future(s, g):
    tot = 0.0
    seenmask = 0
    for i in range(g, -1, -1):
        x = s[i]
        L = (seenmask & ((1 << x) - 1)).bit_count()
        tot -= 0.5 ** L
        seenmask |= 1 << x
    rec = 0
    mx = -1
    for x in s:
        if x > mx:
            mx = x
            rec += 1
    return tot + 0.25 * rec


def flipsum(s, g):
    # 前にある自分より大きい紙の数をビットで数える（元の二重ループと同じ値）
    tot = 0
    mx = -1
    seen = 0
    for x in s:
        if x == g:
            seen |= 1 << x
            continue
        if x > mx:
            tot += 1
            mx = x
        else:
            tot += (seen >> (x + 1)).bit_count()
        seen |= 1 << x
    return tot



def solve(s, Tmask, g, limit=400, allowed=None):
    betw = _TGT.get(Tmask)
    if betw is None:
        betw = _TGT[Tmask] = make_target(Tmask, g)
    ops = []
    D = dist(s, Tmask, betw, g)
    n = g + 1
    while D > 0:
        best = None
        # 動かす必要が高い紙から試す：F（下に小さい目標記録がある）→ 目標でない記録 → その他
        F = 0
        mn = n + 5
        for i in range(g, -1, -1):
            y = s[i]
            if mn < y:
                F |= 1 << y
            elif Tmask >> y & 1:
                mn = y
        # A non-target paper outside F can reduce the distance only when
        # it is the sole remaining blocker before its next target record.
        # Keep g-1 as well, because the two full-cover papers are identical.
        eligible = F | Tmask | (1 << (g - 1))
        seen = 0
        for y in s:
            bit = 1 << y
            if not (F & bit):
                c = seen & betw[y]
                if c and not (c & (c - 1)):
                    eligible |= c
                if y == g and c.bit_count() == 2 and not (F & (3 << (g - 1))) and (seen >> (g - 1) & 1):
                    eligible |= c
                seen |= bit
        allvis = visible(s, g)
        vis = [x for x in allvis if eligible >> x & 1]
        if allowed is not None:
            exposed=[];covered=0
            for x in s:
                paper=(1<<min(x+1,g))-1
                if paper&allowed&~covered:exposed.append(x)
                covered|=paper
            vis=[x for x in vis if x in exposed]
        order = [y for y in vis if F >> y & 1] + [y for y in vis if not F >> y & 1 and not Tmask >> y & 1]             + [y for y in vis if not F >> y & 1 and Tmask >> y & 1]
        base_flip = flipsum(s, g)
        ranks = {y: i for i, y in enumerate(allvis)}
        for x in order:
            ns = s[:]
            cur = ns.index(x)
            ns.pop(cur)
            ns.insert(0, x)
            ps = [0] * n
            for i, y in enumerate(ns):
                ps[y] = i
            cost = base_flip + cur - ranks[x]
            mx = -1
            bestcost = 10**9
            for d in range(n):
                if d:
                    y = ns[d]
                    if x < y:
                        cost += 1 - (x > mx)
                    else:
                        cost += -1 + (y > mx)
                    if y > mx:
                        mx = y
                    ns[d - 1] = y
                    ns[d] = x
                    ps[y] = d - 1
                    ps[x] = d
                if d == cur or (FLIP_STEP and cost >= bestcost):
                    continue
                if pdist(ps, Tmask, g, D - 1) == D - 1:
                    key = (cost, d) if FLIP_STEP else (future(ns, g), d)
                    if best is None or key < best[0]:
                        best = (key, ns[:], x, d)
                        bestcost = cost
            if best is not None:
                break
        if best is None or len(ops) >= limit:
            return None
        s[:] = best[1]
        ops.append((best[2], best[3]))
        D -= 1
    return ops


def canonical(Tmask, g):
    """目標の記録集合を表す標準の並び：記録 r ごとに「r，前の記録との間の番号（昇順）」．"""
    out = []
    prev = -1
    for r in range(g + 1):
        if Tmask >> r & 1:
            out.append(r)
            out.extend(range(prev + 1, r))
            prev = r
    return out


def quick_solve(s, target, g):
    n=g+1
    betw=[0]*n
    prev=-1
    for x in range(n):
        if target>>x&1:
            betw[x]=((1<<x)-1)&~((1<<(prev+1))-1)
            prev=x
    ops=[]
    while True:
        F=0;mn=n+5
        for y in reversed(s):
            if mn<y:F|=1<<y
            elif target>>y&1:mn=y
        if F:
            mx=-1
            for cur,x in enumerate(s):
                if x>mx:
                    mx=x
                    if F>>x&1:
                        break
            else:raise AssertionError('no visible F')
            if target>>x&1:
                small=target&((1<<x)-1)
            else:
                high=target>>x
                r=x+(high&-high).bit_length()-1
                small=target&((1<<(r+1))-1)
            last=max(i for i,y in enumerate(s) if small>>y&1)
            s.pop(cur)
            d=last-(cur<last)+1
            s.insert(d,x)
            ops.append((x,d))
        else:
            seen=0
            for cur,x in enumerate(s):
                c=seen&betw[x]
                if c:
                    if x==g and s.index(g-1)<cur:
                        x=g-1;at=s.index(x)
                        s.pop(at);d=s.index(g)+1
                        s.insert(d,x)
                    else:
                        d=next(i for i,y in enumerate(s) if c>>y&1)
                        s.pop(cur);s.insert(d,x)
                    ops.append((x,d))
                    break
                seen|=1<<x
            else:return ops
        if len(ops)>n+1:raise AssertionError('too many operations')


def emergency(s, Tmask, g, free=0):
    if free:
        ps=[0]*(g+1)
        for i,x in enumerate(s):ps[x]=i
        best=(pdist(ps,Tmask,g),0,Tmask)
        for m in (Tmask&~free,Tmask|free):
            cand=(pdist(ps,m,g),(m^Tmask).bit_count(),m)
            if cand<best:best=cand
        Tmask=best[2]
    return quick_solve(s,Tmask,g)


def plan(A,h,seed,extra=0,payload=False):
 rng=random.Random(seed); g=64-h; dm=(1<<g)-1
 # PyPy では 2^63 以上の整数が遅いので，土台 Ab と取っ手 Ah に分けて計算する（結果は同じ）
 Ab=[a&dm for a in A]; Ah=[a>>g for a in A]

 basis_cost=[[0]*256 for _ in range(256)]
 metric_cost=[[0]*256 for _ in range(256)]
 for u in range(256):
  for v in range(u):
   x=Ab[u]^Ab[v];cost=0;au=Ab[u]
   for bi in range(PARTS):
    hm=(x>>(bi*Z_))&((1<<Z_)-1)
    color=(au>>(bi*Z_))&hm
    while hm>511:
     cost+=PATTERN_COST[TERNARY[hm&511]+TERNARY[color&511]]
     hm>>=9;color>>=9
    cost+=PATTERN_COST[TERNARY[hm]+TERNARY[color]]
   basis_cost[u][v]=basis_cost[v][u]=cost
   cost=cost*BW+HW*((Ah[u]^Ah[v]).bit_count())
   metric_cost[u][v]=metric_cost[v][u]=cost
 metric=lambda u,v:metric_cost[u][v]

 edges=sorted(((metric(u,v),rng.random(),u,v) for u in range(256) for v in range(u)))
 taken=set(); pairs=[]
 for _,_,u,v in edges:
  if u not in taken and v not in taken:
   pairs.append((u,v));taken.update((u,v))
 # improve total agreement by pair exchanges
 for it in range(3):
  changed=False
  for i in range(128):
   u,v=pairs[i]
   for j in range(i):
    x,y=pairs[j]; old=metric(u,v)+metric(x,y)
    c1=metric(u,x)+metric(v,y)
    c2=metric(u,y)+metric(v,x)
    if min(c1,c2)<old:
     if c1<=c2:pairs[i],pairs[j]=(u,x),(v,y)
     else:pairs[i],pairs[j]=(u,y),(v,x)
     u,v=pairs[i];changed=True
  if not changed:break
 if extra:
  pairs.sort(key=lambda uv:metric(*uv),reverse=True)
  pairs=[(u,u) for pair in pairs[:extra] for u in pair]+pairs[extra:]
 M=len(pairs)
 sizes=[2*(M//(2*h)+(b<M//2%h)) for b in range(h)]
 if REVERSE:sizes.reverse()
 if CUSTOM:sizes=CUSTOM[:]
 assert sum(sizes)==M and len(sizes)==h
 for assign_round in range(2):
  slots=[(b,c) for b,n in enumerate(sizes) for c in range(2) for _ in range(n//2)]
  opts=[]
  if not FLOW:
   for u,v in pairs:
    o=[k for k,(b,c) in enumerate(slots) if (Ah[u]>>b&1)==c and (Ah[v]>>b&1)==c]
    rng.shuffle(o); opts.append(o)
 
  if FLOW:
   sink=M+1+2*h; net=[[] for _ in range(sink+1)]
   def edge(a,b,cap,cost):
    net[a].append([b,len(net[b]),cap,cost]);net[b].append([a,len(net[a])-1,0,-cost])
    return net[a][-1]
   refs=[[] for _ in range(M)]
   for p,(u,v) in enumerate(pairs):
    edge(0,1+p,1,0)
    for b in range(h):
     c=(Ah[u]>>b)&1
     if ((Ah[v]>>b)&1)!=c:continue
     same=(~(Ah[u]^Ah[v]))&((1<<b)-1)
     weight=(1 if u==v else 2)*(same.bit_count()-(sizes[b]-1))
     refs[p].append((b,c,edge(1+p,1+M+2*b+c,1,2*h-weight)))
   for b in range(h):
    for c in range(2):edge(1+M+2*b+c,sink,sizes[b]//2,0)
   pot=[0]*(sink+1)
   for flow in range(M):
    dd=[10**9]*(sink+1);dd[0]=0;prev=[None]*(sink+1);q=[(0,0)]
    while q:
     d,x=heapq.heappop(q)
     if dd[x]!=d:continue
     for ei,e in enumerate(net[x]):
      y,rev,cap,cost=e
      if cap:
       nd=d+cost+pot[x]-pot[y]
       if nd<dd[y]:
        dd[y]=nd;prev[y]=(x,ei);heapq.heappush(q,(nd,y))
    if prev[sink] is None:return None
    for x in range(sink+1):
     if dd[x]<10**9:pot[x]+=dd[x]
    x=sink
    while x:
     y,ei=prev[x];e=net[y][ei];e[2]-=1;net[x][e[1]][2]+=1;x=y
   assigned={}
   for p,row in enumerate(refs):
    for b,c,e in row:
     if e[2]==0:assigned.setdefault((b,c),[]).append(p)
   owners=[assigned[b,c].pop() for b,c in slots]
  else:
   owners=[-1]*M
   def aug(p,seen):
    for q in opts[p]:
     if q in seen:continue
     seen.add(q)
     if owners[q]<0 or aug(owners[q],seen):owners[q]=p;return True
    return False
   for p in sorted(range(M),key=lambda p:len(opts[p])):
    if not aug(p,set()):return None
  pools=[[[],[]] for _ in range(h)]
  for q,p in enumerate(owners):
   b,c=slots[q];pools[b][c].append(p)
  banks=[]
  for b in range(h):
   banks.append([pools[b][c][i] for i in range(sizes[b]//2) for c in range(2)])
  if assign_round==0:
   # Assigned-bank-aware exchanges. Preserve the own-handle color of every slot.
   assigned_bank={p:b for b,bank in enumerate(banks) for p in bank}
   assigned_color={p:(Ah[pairs[p][0]]>>assigned_bank[p])&1 for p in range(M)}
   colors=[[(a>>b)&1 for a in Ah] for b in range(h)]
   prefixes=[(1<<b)-1 for b in range(h)]
   def joint_cost(u,v,b):
    if u==v:return 128*(sizes[b]-b)
    x=Ah[u]^Ah[v]
    return basis_cost[u][v]+256*(x&prefixes[b]).bit_count()+256*(sizes[b]-b)
   costs=[joint_cost(*pair,assigned_bank[p]) for p,pair in enumerate(pairs)]
   for iteration in range(1):
    changed=False
    for i in range(M):
     bi=assigned_bank[i];ci=assigned_color[i];u,v=pairs[i]
     for j in range(i):
      bj=assigned_bank[j];cj=assigned_color[j];x,y=pairs[j]
      if u==v and x==y:continue
      old=costs[i]+costs[j]
      if u==v:
       candidates=[((u,x),(y,y)),((u,y),(x,x)),((x,x),(u,y)),((y,y),(u,x))]
      elif x==y:
       candidates=[((u,x),(v,v)),((v,x),(u,u)),((u,u),(v,x)),((v,v),(u,x))]
      else:
       candidates=[((u,x),(v,y)),((u,y),(v,x)),((v,y),(u,x)),((v,x),(u,y))]
      best=None
      for pi,pj in candidates:
       if colors[bi][pi[0]]!=ci or colors[bi][pi[1]]!=ci:continue
       if colors[bj][pj[0]]!=cj or colors[bj][pj[1]]!=cj:continue
       cost=joint_cost(*pi,bi)+joint_cost(*pj,bj)
       if cost<old:old=cost;best=pi,pj
      if best is not None:
       pairs[i],pairs[j]=best;u,v=pairs[i];changed=True
       costs[i]=joint_cost(*pairs[i],bi);costs[j]=joint_cost(*pairs[j],bj)
    if not changed:break
  
  
   # Move two papers between banks while keeping both banks alternating.
   weights=[1 if u==v else 2 for u,v in pairs]
   agree=[[(~(Ah[u]^Ah[v]))&((1<<b)-1) for b in range(h)] for u,v in pairs]
   agree=[[x.bit_count() for x in row] for row in agree]
   colors=[[(Ah[u]>>b)&1 if ((Ah[u]^Ah[v])>>b&1)==0 else -1 for b in range(h)] for u,v in pairs]
   for iteration in range(40):
    bank_weights=[sum(weights[p] for p in bk) for bk in banks]
    best_delta=0;best=None
    for src,bk in enumerate(banks):
     if len(bk)<=2:continue
     for dst in range(h):
      if src==dst:continue
      choices=[[None,None],[None,None]]
      for p in bk:
       dc=colors[p][dst]
       if dc<0:continue
       sc=colors[p][src]
       val=weights[p]*(sizes[dst]-sizes[src]+4+agree[p][src]-agree[p][dst])
       entry=choices[sc][dc]
       if entry is None or val<entry[0]:choices[sc][dc]=(val,p)
      for c in range(2):
       x=choices[0][c];y=choices[1][1-c]
       if x is None or y is None:continue
       delta=2*(bank_weights[dst]-bank_weights[src])+x[0]+y[0]
       if delta<best_delta:best_delta=delta;best=src,dst,x[1],y[1]
    if best is None:break
    src,dst,p,q=best
    banks[src].remove(p);banks[src].remove(q);banks[dst].extend((p,q))
    sizes[src]-=2;sizes[dst]+=2
   for b,bk in enumerate(banks):
    zero=[p for p in bk if colors[p][b]==0];one=[p for p in bk if colors[p][b]==1]
    assert len(zero)==len(one)
    banks[b]=[p for i in range(len(zero)) for p in (zero[i],one[i])]
 bankof={p:b for b,bank in enumerate(banks) for p in bank}
 prodpair={u:p for p,pair in enumerate(pairs) for u in pair}
 holes=[Ab[u]^Ab[v] for u,v in pairs]
 return pairs,banks,bankof,prodpair,holes



def plan0(A,h,seed,extra=0,payload=False):
 rng=random.Random(seed); g=64-h; dm=(1<<g)-1
 # PyPy では 2^63 以上の整数が遅いので，土台 Ab（下位 g ビット）と取っ手 Ah（上位）に分けて計算する（結果は同じ）
 Ab=[a&dm for a in A]; Ah=[a>>g for a in A]
 MT=[[((Ab[u]^Ab[v]).bit_count()*(2 if PAIRMODE else 1)+((Ah[u]^Ah[v]).bit_count() if PAIRMODE else 0)) for v in range(256)] for u in range(256)]
 metric=lambda u,v: MT[u][v]
 edges=sorted(((MT[u][v],rng.random(),u,v) for u in range(256) for v in range(u)))
 taken=set(); pairs=[]
 for _,_,u,v in edges:
  if u not in taken and v not in taken:
   pairs.append((u,v));taken.update((u,v))
 # improve total agreement by pair exchanges
 for it in range(3):
  changed=False
  for i in range(128):
   u,v=pairs[i]
   for j in range(i):
    x,y=pairs[j]; old=metric(u,v)+metric(x,y)
    c1=metric(u,x)+metric(v,y)
    c2=metric(u,y)+metric(v,x)
    if min(c1,c2)<old:
     if c1<=c2:pairs[i],pairs[j]=(u,x),(v,y)
     else:pairs[i],pairs[j]=(u,y),(v,x)
     u,v=pairs[i];changed=True
  if not changed:break
 if extra:
  pairs.sort(key=lambda uv:(Ab[uv[0]]^Ab[uv[1]]).bit_count(),reverse=True)
  pairs=[(u,u) for pair in pairs[:extra] for u in pair]+pairs[extra:]
 return pairs


def optimize(A,pairs,mode,seed=3,steps=30000):
    rng=random.Random(seed);C=[[0]*G_ for _ in range(G_)];U=[[0]*G_ for _ in range(G_)]
    Ab=[a&((1<<G_)-1) for a in A]
    for u,v in pairs:
        js=[j for j in range(G_) if (Ab[u]^Ab[v])>>j&1]
        for j in js:
            for k in js:
                U[j][k]+=1;C[j][k]+=1 if (Ab[u]>>j&1)==(Ab[u]>>k&1) else -1
    perm=list(range(G_));sign=[1]*G_
    def val(a,b):return U[a][b] if mode=='unsigned' else C[a][b]*sign[a]*sign[b]
    def score():return sum(val(perm[a],perm[b]) for a in range(G_) for b in range(a) if a//Z_==b//Z_)
    cur=score();best=(cur,perm[:],sign[:])
    assert mode=='signed'
    # 元の書き方（val と generator の和）と同じ乱数列・同じ値になるように，ループを素直に書き直した（PyPy で速くするため）
    rnd=rng.random;rr=rng.randrange;smp=rng.sample;R36=range(G_);exp=math.exp
    fields = [[sum(C[x][y] * sign[y] for y in perm[lo:lo+Z_])
               for x in R36] for lo in range(0, G_, Z_)]
    bestv=cur
    for it in range(steps):
        T=5*(.01**(it/steps))
        if rnd()<.35:
            a=rr(G_);x=perm[a];la=a//Z_;Cx=C[x];sx=sign[x]
            delta=-2*sx*(fields[la][x]-Cx[x]*sx)
            if delta>=0 or rnd()<exp(delta/T):
                sign[x]=-sx;cur+=delta
                f=fields[la]
                for q in R36:
                    f[q]-=2*C[q][x]*sx
        else:
            a,b=smp(R36,2)
            la=a//Z_;lb=b//Z_
            if la==lb:continue
            x,y=perm[a],perm[b];Cx=C[x];Cy=C[y];sx=sign[x];sy=sign[y]
            fa,fb=fields[la],fields[lb]
            delta=sy*(fa[y]-Cy[x]*sx)-sx*(fa[x]-Cx[x]*sx)
            delta+=sx*(fb[x]-Cx[y]*sy)-sy*(fb[y]-Cy[y]*sy)
            if delta>=0 or rnd()<exp(delta/T):
                perm[a],perm[b]=y,x;cur+=delta
                for q in R36:
                    d=C[q][y]*sy-C[q][x]*sx
                    fa[q]+=d;fb[q]-=d
        if cur>bestv:bestv=cur;best=(cur,perm[:],sign[:])
    _,perm,sign=best
    mask=sum((sign[j]<0)<<j for j in range(G_))
    AA=[(a&~((1<<G_)-1))|sum((((a^mask)>>j)&1)<<i for i,j in enumerate(perm)) for a in A]
    return AA,dict(objective=best[0],perm=perm,flip_original=mask)


def run_stair16(N, K, P, R, Astr):
    sizes = [16] * 4
    pats = []
    groups = []
    w = 0
    for g in sizes:
        row = []
        for i in range(g + 1):
            sh = "1" * i + "0" + "." * (g - i - 1) if i < g else "1" * g
            s = ["."] * N
            for j in range(g):
                s[w + j] = sh[j]
            row.append(len(pats))
            pats.append("".join(s))
        groups.append((g, w, row))
        w += g
    while len(pats) < K:
        pats.append("." * N)
    print("\n".join(pats))
    sys.stdout.flush()
    tmask = [[0] * len(groups) for _ in range(P)]
    for v in range(P):
        for gi, (g, w0, row) in enumerate(groups):
            t = 1 << g
            for j in range(g):
                if Astr[v][w0 + j] == "0":
                    t |= 1 << j
            tmask[v][gi] = t
    stack = list(range(K))
    gstate = [list(range(g + 1)) for g, _, _ in groups]
    member_sets = [set(row) for _, _, row in groups]

    def global_move(k, local_d, members):
        stack.remove(k)
        cnt = 0
        d = len(stack)
        for i, x in enumerate(stack):
            if x in members:
                if cnt == local_d:
                    d = i
                    break
                cnt += 1
        stack.insert(d, k)
        return f"{k} {d}"

    for _ in range(R):
        a = int(input())
        if a == -1:
            sys.exit()
        ops = []
        for gi, (g, w0, row) in enumerate(groups):
            s = gstate[gi]
            if time.perf_counter() - T0 > TIME_BUDGET:
                res = emergency(s, tmask[a][gi], g)
            else:
                res = solve(s, tmask[a][gi], g)
            if res is None:
                continue
            for x, d in res:
                ops.append(global_move(row[x], d, member_sets[gi]))
        print(len(ops))
        if ops:
            print("\n".join(ops))
        sys.stdout.flush()


def main():
    N, K, P, R = map(int, input().split())
    Astr = [input().strip() for _ in range(P)]
    A = [sum((c == "1") << j for j, c in enumerate(a)) for a in Astr]
    h, parts = H, PARTS
    g = 64 - h
    z = g // parts
    pl = None
    perm = None
    pl0 = None
    for seed in range(30):
        try:
            pl0 = plan0(A, h, seed, EXTRA, 'pairs')
        except Exception:
            pl0 = None
        if pl0 is not None:
            break
    if pl0 is not None:
        A, transform = optimize(A, pl0, "signed", steps=int(os.environ.get("SA_STEPS", "30000")))
        perm = transform['perm']
        flip_original = transform['flip_original']
    for seed in range(30):
        try:
            pl = plan(A, h, seed, EXTRA, True)
        except Exception:
            pl = None
        if pl is not None:
            break
    if pl is None:
        run_stair16(N, K, P, R, Astr)
        return
    pairs, banks, bankof, prodpair, holes = pl
    B = g + parts
    # 論理番号：0..B-1 土台（組 bi の紙 x は bi*(z+1)+x），B+p 組の紙，残りは全部穴
    phys = list(range(B)) + [B + p for bank in banks for p in bank] + list(range(B + len(pairs), K))
    cov = [0] * K
    ink = [0] * K
    for bi in range(parts):
        for x in range(z):
            cov[bi * (z + 1) + x] = ((1 << (x + 1)) - 1) << (bi * z)
            ink[bi * (z + 1) + x] = ((1 << x) - 1) << (bi * z)
        cov[bi * (z + 1) + z] = ink[bi * (z + 1) + z] = ((1 << z) - 1) << (bi * z)
    for p, (u, v) in enumerate(pairs):
        bb = bankof[p]
        cov[B + p] = (((1 << g) - 1) & ~holes[p]) | (1 << (g + bb)) | \
            ((((1 << (g + bb)) - 1) ^ ((1 << g) - 1)) & ~(A[u] ^ A[v]))
        ink[B + p] = A[u] & cov[B + p]
    # 実際の紙番号＝最初の重ね順の位置
    real = [0] * K
    for i, x in enumerate(phys):
        real[x] = i
    lines = []
    for x in phys:
        c, k = cov[x], ink[x]
        lines.append("".join(("1" if k >> j & 1 else "0") if c >> j & 1 else "." for j in range(N)))
    if perm is not None:
        # 並べ替え・白黒反転した土台の窓を，元の窓の位置に戻して出力する
        decoded_lines = []
        for line in lines:
            o = list(line)
            for i, j in enumerate(perm):
                c = line[i]
                o[j] = str(int(c) ^ ((flip_original >> j) & 1)) if c != '.' else '.'
            decoded_lines.append(''.join(o))
        lines = decoded_lines
    print("\n".join(lines))
    sys.stdout.flush()
    T_START = time.perf_counter() - T0


    # PyPy で遅い 2^63 以上の整数を注文ごとの処理で使わないよう，土台と取っ手に分けておく（結果は同じ）
    Ab = [x & ((1 << g) - 1) for x in A]
    Ah = [x >> g for x in A]
    covh = [c >> g for c in cov]
    inkh = [c >> g for c in ink]

    # Expected remaining cost before the next request in this bank.
    return_values = []
    for bb, bk in enumerate(banks):
        L = len(bk)
        weights = [1 if pairs[p][0] == pairs[p][1] else 2 for p in bk]
        W = sum(weights)
        missing = [0, 0]
        for a in range(P):
            if not (covh[B + prodpair[a]] >> bb & 1):
                missing[Ah[a] >> bb & 1] += 1
        colors = [Ah[pairs[p][0]] >> bb & 1 for p in bk]
        retrieval = [sum(w * ((j - i) % L) for j, w in enumerate(weights)) for i in range(L)]
        values = [0.0] * L
        for iteration in range(160):
            values = [(retrieval[i] + missing[1 - colors[i]] * (1 + values[(i + 1) % L])) / (W + missing[1 - colors[i]]) for i in range(L)]
        return_values.append(values)

    states = [list(range(z + 1)) for _ in range(parts)]
    pos = [0] * h
    active = None
    out = []

    def move(x, d):
        phys.remove(x)
        phys.insert(d, x)
        out.append(f"{real[x]} {d}")

    def rotate(bb, steps):
        bank2 = banks[bb]
        for _ in range(steps):
            head = B + bank2[pos[bb]]
            tail = B + bank2[(pos[bb] - 1) % len(bank2)]
            phys.remove(head)
            phys.insert(phys.index(tail) + 1, head)
            out.append(f"{real[head]} {phys.index(head)}")
            pos[bb] = (pos[bb] + 1) % len(bank2)


    helper = None
    handle_mask = ((1 << h) - 1) << g
    def compatible(q, p, a, late=False):
        if bankof[q] == bankof[p]:
            return False
        cq = covh[B + q]
        if not late and cq >> bankof[p] & 1:
            return False
        return not ((inkh[B + q] ^ Ah[a]) & cq & ~covh[B + p])

    def restore(q, a):
        ab = bankof[q]
        bk = banks[ab]
        L = len(bk)
        pa = pos[ab]
        p = prodpair[a]
        if bankof[p] == ab:
            cf = (bk.index(p) - pa) % L
            ce = (bk.index(p) - pa - 1) % L
        elif not (covh[B + p] >> ab & 1):
            want = Ah[a] >> ab & 1
            cf = int((Ah[pairs[q][0]] >> ab & 1) != want)
            ce = int((Ah[pairs[bk[(pa + 1) % L]][0]] >> ab & 1) != want)
        else:
            cf = return_values[ab][pa]
            ce = return_values[ab][(pa + 1) % L]
        phys.remove(B + q)
        if ce < cf:
            i = phys.index(B + bk[(pa - 1) % L]) + 1
            pos[ab] = (pa + 1) % L
        else:
            i = phys.index(B + bk[(pa + 1) % L])
        phys.insert(i, B + q)
        out.append(f"{real[B + q]} {i}")


    def keep_active(a, p):
        # All foundation moves must be visible through the active paper's holes.
        pending=[]
        for bi,s in enumerate(states):
            hm=(holes[p]>>(z*bi))&((1<<z)-1)
            if not hm:
                pending.append((s[:],[]))
                continue
            rec=0;mx=-1
            for x in s:
                if x>mx:rec|=1<<x;mx=x
            m0=(rec&~hm)|(((~Ab[a])>>(z*bi))&hm)
            free=((1<<z)-1)&~hm
            fixed=m0&~free
            candidates=[];ts=tuple(s)
            _CTX[0]=ts
            for m in masks_of(m0,free):
                candidates.append((cdist(ts,m,z),(m^m0).bit_count(),m))
            candidates.sort()
            minimum=candidates[0][0]
            found=None
            for distance,_,m in candidates:
                if distance>minimum:break
                ns=s[:]
                ops=solve(ns,m,z,allowed=hm)
                if ops is not None:
                    found=ns,ops;break
            if found is None:return False
            pending.append(found)
        for bb,bk in enumerate(banks):
            if not (covh[B+p]>>bb&1) and ((Ah[pairs[bk[pos[bb]]][0]]^Ah[a])>>bb&1):
                rotate(bb,1)
        for bi,(ns,ops) in enumerate(pending):
            states[bi][:]=ns
            for x,d in ops:
                y=bi*(z+1)+x
                phys.remove(y)
                dest=1+bi*(z+1)+d
                phys.insert(dest,y)
                out.append(f"{real[y]} {dest}")
        return True

    look_n = int(os.environ.get('FLIP_LOOK', '32'))
    look_three = int(os.environ.get('LOOK_THREE', '1'))
    look_blend = int(os.environ.get('LOOK_BLEND', '2'))
    look_patterns = []
    for bi in range(parts):
        row = []
        for i in range(look_n // 2):
            aa = (i * P // (look_n // 2) + 17) % P
            pp = prodpair[aa]
            for aa in pairs[pp]:
                hm2 = (holes[pp] >> (z * bi)) & ((1 << z) - 1)
                white = ((~Ab[aa]) >> (z * bi)) & hm2
                row.append((hm2, white))
        look_patterns.append(row)
    def look_cost(state, bi):
        ps = [0] * (z + 1)
        rec = 0
        mx = -1
        for i, x in enumerate(state):
            ps[x] = i
            if x > mx:
                rec |= 1 << x
                mx = x
        total = 0
        for hm2, white in look_patterns[bi]:
            if not hm2:continue
            target = (rec & ~hm2) | white
            d = pdist(ps, target, z)
            if look_three and d:
                black = white | (1 << z)
                whiteall = white | (((1 << (z + 1)) - 1) & ~hm2)
                if black != target:
                    d = min(d, pdist(ps, black, z, d))
                if d and whiteall != target:
                    d = min(d, pdist(ps, whiteall, z, d))
            total += d
        return total

    for k in range(R):
        a = int(input())
        if a == -1:
            sys.exit()
        out = []
        if active is not None and prodpair[a]==active and helper is None and keep_active(a, active):
            print(len(out))
            if out:print("\n".join(out))
            sys.stdout.flush()
            continue
        p = prodpair[a]
        made_helper = False
        if helper is None and active is not None and compatible(active, p, a):
            cq = covh[B + active] & ~covh[B + p]
            saved = 0
            for bb, bk in enumerate(banks):
                if bb != bankof[active] and (cq >> bb & 1):
                    saved += ((Ah[pairs[bk[pos[bb]]][0]] ^ Ah[a]) >> bb) & 1
            if saved >= 1:
                move(B + active, B)
                helper = active
                made_helper = True
        if active is not None and not made_helper:
            restore(active, a)
        if helper is not None and helper != p and not compatible(helper, p, a):
            restore(helper, a)
            helper = None
        p = prodpair[a]
        b = bankof[p]
        bank = banks[b]
        if helper != p:
            rotate(b, (bank.index(p) - pos[b]) % len(bank))
        deferred_helper = None
        if helper is None and int(os.environ.get('PICK_HELPER', '1')):
            mismatch = 0
            for bb, bank2 in enumerate(banks):
                if ((Ah[pairs[bank2[pos[bb]]][0]] ^ Ah[a]) >> bb) & 1:
                    mismatch |= 1 << bb
            choice = None
            bestsaved = int(os.environ.get('HELP_MIN', '2')) - 1
            maxdepth = int(os.environ.get('HELP_DEPTH', '2'))
            for bb, bank2 in enumerate(banks):
                if bb == b:
                    continue
                for depth in range(min(len(bank2), maxdepth + 1)):
                    q = bank2[(pos[bb] + depth) % len(bank2)]
                    if compatible(q, p, a, True):
                        saved = (mismatch & covh[B + q] & ~covh[B + p]).bit_count() - depth
                        if saved > bestsaved:
                            bestsaved = saved
                            choice = (q, bb, depth)
            if choice is not None:
                q, bb, depth = choice
                rotate(bb, depth)
                if covh[B + q] >> b & 1:
                    deferred_helper = q
                else:
                    move(B + q, B)
                helper = q
        for bb, bank2 in enumerate(banks):
            if not (covh[B + p] >> bb & 1) and (helper is None or not (covh[B + helper] >> bb & 1)) and ((Ah[pairs[bank2[pos[bb]]][0]] ^ Ah[a]) >> bb & 1):
                rotate(bb, 1)
        late = time.perf_counter() - T0 > TIME_BUDGET
        for bi, s in enumerate(states):
            hm = (holes[p] >> (z * bi)) & ((1 << z) - 1)
            rec = 0
            mx = -1
            for x in s:
                if x > mx:
                    rec |= 1 << x
                    mx = x
            mask = (rec & ~hm) | (((~Ab[a]) >> (z * bi)) & hm)
            if late:
                ops = emergency(s, mask | (1 << z), z, ((1 << z) - 1) & ~hm)
            else:
                m0 = mask
                ts = tuple(s)
                val = (cdist(ts, mask, z), 0)
                allv = []
                reuse = None
                if hm and val[0] > 0:
                    free = ((1 << z) - 1) & ~hm
                    base = m0 & ~free
                    _CTX[0] = ts
                    _HCV.clear()
                    for m in masks_of(m0, free):
                        dv = _HCV.get(m)
                        v = (cdist(ts, m, z) if dv is None else dv, (m ^ m0).bit_count())
                        allv.append((v[1], m, v[0]))
                        if v < val:
                            mask, val = m, v
                            if v[0] == 0:
                                break
                if FLIP_TARGET and hm and val[0] > 0 and time.perf_counter() - T0 < T_START + (BASE_FLIP_BUDGET - T_START) * (k + 1) / R:
                    use_look = time.perf_counter() - T0 < T_START + (FLIP_BUDGET - T_START) * (k + 1) / R
                    cands = [(fl, m) for fl, m, dv in allv if dv == val[0]]
                    cands.sort()
                    bestc = None
                    for _, m in cands[:FLIP_TARGET]:
                        s2 = s[:]
                        o2 = solve(s2, m, z)
                        if o2 is None:
                            continue
                        fl = flipsum(s2, z)
                        key = (len(o2), look_cost(s2, bi) + look_blend * fl, fl) if use_look else (len(o2), fl, fl)
                        if bestc is None or key < bestc[0]:
                            bestc = (key, m, o2, s2)
                    if bestc is not None:
                        mask = bestc[1]
                        reuse = (bestc[2], bestc[3])
                if reuse is not None:
                    # 選んだ目標は候補として解いてあるので，その手順をそのまま使う（解き直しと同じ結果）
                    ops = reuse[0]
                    s[:] = reuse[1]
                else:
                    ops = solve(s, mask, z)
                if ops is None:
                    ops = emergency(s, mask | (1 << z), z)
            for x, d in ops:
                y = bi * (z + 1) + x
                phys.remove(y)
                phys.insert(bi * (z + 1) + d, y)
                out.append(f"{real[y]} {bi * (z + 1) + d}")
        move(B + p, 0)
        if deferred_helper is not None:
            move(B + deferred_helper, B + 1)
        if helper == p:helper = None
        active = p
        print(len(out))
        if out:
            print("\n".join(out))
        sys.stdout.flush()


main()
