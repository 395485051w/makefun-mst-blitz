import os,sys
def main():
    data=b""
    out=None
    try:
        names=[f for f in os.listdir("/input") if f.endswith(".in")]
    except OSError:
        names=[]
    if names:
        name=sorted(names)[0]
        with open("/input/"+name,"rb") as fh:
            data=fh.read()
        out="/output/"+name[:-2]+"out"
    else:
        data=sys.stdin.buffer.read()
    a=list(map(int,data.split()))
    if len(a)<2:
        ans="-1"
    else:
        n,m=a[0],a[1]
        if n<=1:
            ans="0" if n==1 else "-1"
        else:
            edges=sorted(zip(a[4:2+3*m:3],a[2:2+3*m:3],a[3:2+3*m:3]))
            parent=list(range(n))
            size=[1]*n
            total=0
            picked=0
            need=n-1
            for w,u,v in edges:
                ru=u
                while parent[ru]!=ru:
                    parent[ru]=parent[parent[ru]]
                    ru=parent[ru]
                rv=v
                while parent[rv]!=rv:
                    parent[rv]=parent[parent[rv]]
                    rv=parent[rv]
                if ru!=rv:
                    if size[ru]<size[rv]:
                        ru,rv=rv,ru
                    parent[rv]=ru
                    size[ru]+=size[rv]
                    total+=w
                    picked+=1
                    if picked==need:
                        break
            ans=str(total) if picked==need else "-1"
    if out:
        os.makedirs("/output",exist_ok=True)
        with open(out,"w") as fh:
            fh.write(ans+"\n")
    else:
        sys.stdout.write(ans+"\n")
if __name__=="__main__":
    main()
