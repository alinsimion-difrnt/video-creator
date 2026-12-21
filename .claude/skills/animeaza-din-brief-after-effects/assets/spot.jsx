// UTF-8 · ExtendScript pentru After Effects
(function () {
    if (!app.project) app.newProject();
    var title="Spot din brief";
    app.beginUndoGroup(title);
    function createSpot() {
    var project=app.project, group=project.items.addFolder(title), fps=30;
    function comp(name,w,h,frames) {
        var c=project.items.addComp(name,w,h,1,frames/fps,fps);
        c.parentFolder=group;
        c.motionBlur=true;
        return c;
    }
    function tr(l,name) { return l.property("ADBE Transform Group").property("ADBE "+name); }
    function place(l,a,b) {
        l.startTime=0;
        l.inPoint=a/fps;
        l.outPoint=b/fps;
        l.motionBlur=true;
        return l;
    }
    function tag(c,f,s) {
        if (c.markerProperty) c.markerProperty.setValueAtTime(f/fps,new MarkerValue(s));
    }
    function animate(l,key,pairs,dimensions) {
        var prop=tr(l,key),i,j,ease=[],z=[];
        for (i=0;i<pairs.length;i++) prop.setValueAtTime(pairs[i][0]/fps,pairs[i][1]);
        for (i=0;i<(dimensions||1);i++) ease.push(new KeyframeEase(0,68));
        if (key==="Position") for (j=0;j<pairs[0][1].length;j++) z.push(0);
        for (i=1;i<=prop.numKeys;i++) {
            prop.setTemporalEaseAtKey(i,ease,ease);
            if (z.length) prop.setSpatialTangentsAtKey(i,z,z);
        }
    }
    function solid(c,n,col,w,h,x,y,a,b) {
        var l=c.layers.addSolid(col,n,Math.round(w),Math.round(h),1,c.duration);
        l.source.parentFolder=group;
        tr(l,"Position").setValue([x,y]);
        return place(l,a,b);
    }
    function caption(c,s,px,ink,maxWidth,x,y,a,b) {
        var l=c.layers.addText(s), p=l.property("ADBE Text Properties").property("ADBE Text Document");
        var d=p.value;
        d.fontSize=px;
        d.applyFill=true;
        d.fillColor=ink;
        d.applyStroke=false;
        d.justification=ParagraphJustification.CENTER_JUSTIFY;
        p.setValue(d);
        var r=l.sourceRectAtTime(0,false);
        if (r.width>maxWidth) {
            d.fontSize=px*maxWidth/r.width;
            p.setValue(d);
            r=l.sourceRectAtTime(0,false);
        }
        tr(l,"Anchor Point").setValue([r.left+r.width/2,r.top+r.height/2]);
        tr(l,"Position").setValue([x,y]);
        l.name=s;
        return place(l,a,b);
    }
    // Cadre la 30 fps. Capătul final este exclusiv.
    var finalFrame=600;
    var scene=[
        [0, "Între două întâlniri?", "Deschidere", "clic"],
        [54, "Prânzul tău", "Identitate", "puls"],
        [102, "Ce alegi azi?", "Întrebare", "pauză"],
        [165, "Deschide meniul", "Demonstrație", "atingere"],
        [243, "Alege ingredientele", "Opțiuni", "două accente"],
        [324, "Întoarce cardul", "Rotație 3D", "trecere"],
        [390, "Verifică alegerea", "Confirmare", "clic"],
        [462, "Gata de comandă", "Rezultat", "semnal"],
        [528, "Vezi meniul", "Încheiere", "rezonanță"]
    ];
    if (!scene.length || scene[0][0]!==0) throw Error("Prima scenă trebuie să înceapă la zero.");
    for (var m=0;m<scene.length;m++) {
        var next=m+1<scene.length?scene[m+1][0]:finalFrame;
        if (next!==Math.floor(next) || next-scene[m][0]<24) throw Error("Verifică durata scenei "+(m+1));
    }
    var paper=[0.99,0.95,0.85], ink=[0.043,0.086,0.16], accent=[1,0.49,0.23];
    function build(name,w,h) {
        var c=comp(name,w,h,finalFrame),u=Math.min(w,h),v=h>w,cx=w*(v?0.48:0.5),cy=h*0.49;
        var cardW=w*(v?0.76:0.67), cardH=u*0.39,i,a,b,l,t,k,bg,arr;
        solid(c,"Fond",ink,w,h,w/2,h/2,0,finalFrame);
        for (i=0;i<scene.length;i++) {
            a=scene[i][0]; b=i+1<scene.length?scene[i+1][0]:finalFrame;
            tag(c,a,scene[i][2]);
            tag(c,a+12,"SFX · "+scene[i][3]);
            bg=comp("Carton "+(i+1)+" · "+name,Math.round(cardW),Math.round(cardH),b-a);
            solid(bg,"Hârtie",paper,bg.width,bg.height,bg.width/2,bg.height/2,0,b-a);
            solid(bg,"Accent",accent,bg.width*0.14,10,bg.width/2,bg.height*0.26,0,b-a);
            caption(bg,scene[i][1],u*0.088,ink,bg.width*0.88,bg.width/2,bg.height*0.54,0,b-a);
            l=c.layers.add(bg);
            l.startTime=a/fps;
            l.inPoint=a/fps;
            l.outPoint=b/fps;
            l.motionBlur=true;
            l.threeDLayer=true;
            k=(i%2===0?1:-1);
            arr=[[a,[cx+0.07*u*k,cy+u*0.04,65]],[a+12,[cx,cy,0]]];
            if (i<scene.length-1) arr.push([b-8,[cx,cy,0]],[b-1,[cx-u*0.055*k,cy,28]]);
            animate(l,"Position",arr);
            if(i===5) animate(l,"Rotate Y",[[a,-64],[a+12,-8],[a+Math.round((b-a-9+12)/2),7],[b-9,0]]);
            else animate(l,"Rotate Y",[[a,9*k],[a+12,0]]);
            if(i>0) animate(l,"Opacity",[[a,55],[a+8,100]]);
            t=solid(c,"Progres "+(i+1),accent,cardW,8,cx,cy+0.28*u,a,b);
            tr(t,"Anchor Point").setValue([0,4]);
            tr(t,"Position").setValue([cx-cardW/2,cy+0.28*u]);
            animate(t,"Scale",[[a,[100*i/scene.length,100]],[a+12,[100*(i+1)/scene.length,100]]],2);
        }
        return c;
    }
    build("Spot 16x9",1920,1080);
    build("Spot 9x16",1080,1920).openInViewer();
    }
    try { createSpot(); } finally { app.endUndoGroup(); }
}());
