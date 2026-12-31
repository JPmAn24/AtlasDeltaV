# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

import numpy as np
from matplotlib import pyplot as plt
import matplotlib as mpl
from matplotlib import patheffects

from matplotlib import ticker

def generateGraph(mdry2, mpropt, isp2, thr2, mdry1, isp1, thr1, rname):
    
    g0 = 9.81066

    def dV1(mp, rprop):
        upper = mp + mdry1 + mpropt
        lower = mp + mdry1 + (rprop * mpropt)
        dv = g0 * isp1 * np.log(upper / lower)
        return dv

    def dV2(mp, rprop):
        upper = mp + mdry2 + (rprop * mpropt)
        lower = mp + mdry2
        dv = g0 * isp2 * np.log(upper / lower)
        return dv

    def dVT(mp, rprop):
        return (dV1(mp, rprop) + dV2(mp, rprop))

    def tJ(mp,rprop):
        m = (rprop * mpropt) + mdry1 + mp
        acc = thr1 / m
        acc /= g0
        return acc
    
    maxPayload = (thr1 / g0) - (mdry1 + mpropt)
    
    # mpy = np.linspace(0,maxPayload,100)
    mpy = np.linspace(0,100,100)
    rprop = np.linspace(0,1,100)
    
    mpys, rprops = np.meshgrid(mpy, rprop)
    
    twrJettison = tJ(mpys,rprops)
    dVValues = dVT(mpys,rprops)
    upperTWR = tJ(mpy,0)
    lowerTWR = tJ(mpy,1)
    
    contLevels = range(0,10000,300)
    
    fig, ax = plt.subplots()
    fig.set_size_inches(20,10)
    ax.plot(mpy,upperTWR,color="black")
    ax.plot(mpy,lowerTWR,color="black")
    conts = ax.contourf(mpys,twrJettison,dVValues,levels=contLevels,
                      cmap=plt.get_cmap("rainbow"))
    contl = ax.contour(mpys,twrJettison,dVValues,levels=contLevels,
                      colors="black")
    labels = ax.clabel(contl,colors="black",fontsize=10)
    for label in labels:
        label.set_path_effects(
            [
                patheffects.withStroke(linewidth=2.5,foreground="white"),
                patheffects.Normal()
            ]
        )
    ax.grid()
    # ax.set_xlim(0,np.ceil(maxPayload))
    ax.set_xlim(0, 100)
    ax.set_xlabel("payload mass (t)")
    ax.set_ylim(min(lowerTWR),7)
    ax.set_ylabel("TWR at booster skirt jettison [G]")
    ax.set_title("Available Delta-V - {} (m/s)".format(rname))
    ax.axvline(x=maxPayload)
    plt.colorbar(conts,ax=ax)
    ax.yaxis.set_major_locator(ticker.MultipleLocator(0.5))
    ax.yaxis.set_minor_locator(ticker.MultipleLocator(0.1))
    ax.xaxis.set_major_locator(ticker.MultipleLocator(10))
    ax.xaxis.set_minor_locator(ticker.MultipleLocator(1))
    
    
    plt.show()

if __name__ == '__main__':
    # generateGraph(1.886, 23, 311, 99.5, 6.186, 293.8, 515.3, "Atlas LV-3A")
    # generateGraph(1.851, 22.3, 313.8, 104.6, 6.151, 296.9, 580, "Atlas SLV-3B")
    # generateGraph(2.286, 31, 313.8, 104.6, 6.586, 298, 626.6, "Atlas II")
    generateGraph(65.8, 468.75, 304, 1944, 125.525, 304, 9720, "Saturn V-B")
