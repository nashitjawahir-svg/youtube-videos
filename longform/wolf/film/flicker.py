# odd vs even pictures: a picture unlike both neighbours, when the neighbours agree, is a flicker
import cv2,numpy as np
from multiprocessing import Pool
def g(f):return cv2.imread('w24/%05d.jpg'%f,cv2.IMREAD_REDUCED_GRAYSCALE_8).astype('f4')
def job(a):
    o=[];p,q=g(a),g(a+1)
    for f in range(a+1,min(a+1712,27395)):
        r=g(f+1);d=min(abs(q-p).mean(),abs(q-r).mean());n=abs(r-p).mean()
        if d>3 and d>2.2*n:o.append((f,round(f/24,2),round(float(d),1),round(float(n),1)))
        p,q=q,r
    return o
if __name__=='__main__':
    with Pool(4) as P:R=sum(P.map(job,range(0,27390,1711)),[])
    print(len(R));print(R)
