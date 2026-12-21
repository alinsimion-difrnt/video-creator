// UTF-8 · ExtendScript pentru After Effects
(function () {
    if (!app.project) app.newProject();
    var title="Demo UI · patru ecrane";
    app.beginUndoGroup(title);
    function createDemo() {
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
    var frames=330,c=comp("Demo UI 16x9",1920,1080,frames);
    var paper=[0.959,0.957,0.934],ink=[0.08,0.09,0.11],accent=[0.05,0.39,0.31],white=[1,1,1];
    function ring(target,x,y,size,stroke,col,a,b) {
        var l=target.layers.addShape(),g=l.property("ADBE Root Vectors Group");
        var el=g.addProperty("ADBE Vector Shape - Ellipse");
        el.property("ADBE Vector Ellipse Size").setValue([size,size]);
        var outline=g.addProperty("ADBE Vector Graphic - Stroke");
        var colorProp=outline.property("ADBE Vector Stroke Color");
        colorProp.setValue(colorProp.value.length===4?[col[0],col[1],col[2],1]:col);
        outline.property("ADBE Vector Stroke Width").setValue(stroke);
        tr(l,"Anchor Point").setValue([0,0]);
        tr(l,"Position").setValue([x,y]);
        l.name="Inel "+size;
        return place(l,a,b);
    }
    function screen(i,head,detail) {
        var ui=comp("Ecran "+(i+1)+" · "+head,540,960,frames);
        solid(ui,"Ramă",ink,540,960,270,480,0,frames);
        solid(ui,"Pagină",white,520,940,270,480,0,frames);
        solid(ui,"Indicator",accent,66,8,270,135,0,frames);
        caption(ui,head,56,ink,450,270,233,0,frames);
        ring(ui,270,430,210,14,accent,0,frames);
        caption(ui,"0"+(i+1),64,ink,174,270,430,0,frames);
        caption(ui,detail,36,ink,450,270,627,0,frames);
        solid(ui,"Buton",accent,404,96,270,760,0,frames);
        caption(ui,"Alege",33,white,360,270,760,0,i===1?170:frames);
        if (i===1) caption(ui,"Selectat",33,white,360,270,760,170,frames);
        return ui;
    }
    solid(c,"Fundal",paper,1920,1080,960,540,0,frames);
    var uiNames=["Meniu","Limonadă","Favorite","Comandă"],details=["Vezi preparatele","Ghimbir și mango","Reia o alegere","Confirmă selecția"];
    var poses=[[222,540,0,28],[1698,540,0,-28],[960,28,58,0],[960,1052,-58,0]];
    var i,p,a,l,begin,stop,finish,s0=[42,42,42],s1=[62,62,62],s2=[90,90,90];
    for (i=0;i<4;i++) {
        p=poses[i]; a=36+3*i;
        stop=[p[0],p[1],0]; begin=[960+(p[0]-960)*1.48,540+(p[1]-540)*1.82,180];
        l=place(c.layers.add(screen(i,uiNames[i],details[i])),a,i===1?211:135);
        l.threeDLayer=true;
        finish=i===1?[960,540,0]:begin;
        animate(l,"Position",[[a,begin],[a+22,stop],[105,stop],[133,finish]]);
        animate(l,"Scale",[[a,s0],[a+22,s1],[105,s1],[133,i===1?s2:s0]],3);
        if(p[2]) animate(l,"Rotate X",[[a,p[2]+(i===2?10:-10)],[a+22,p[2]]]);
        if(p[3]) animate(l,"Rotate Y",[[a,p[3]*1.45],[a+22,p[3]],[105,p[3]],[133,i===1?0:p[3]*1.45]]);
        if (i===1) animate(l,"Opacity",[[200,100],[210,0]]);
    }
    function line(s,a,b) {
        var q=caption(c,s,85,ink,920,960,540,a,b);
        animate(q,"Position",[[a,[960,574]],[a+9,[960,540]],[b-8,[960,540]],[b-1,[960,515]]]);
        animate(q,"Opacity",[[a,12],[a+8,100],[b-8,100],[b-1,0]]);
    }
    line("Tot meniul",0,36);
    line("într-un singur loc.",36,75);
    line("Tu alegi.",75,105);
    var touch=ring(c,960,792,39,9,white,137,191);
    animate(touch,"Position",[[137,[1260,910]],[164,[960,792]]]);
    animate(touch,"Scale",[[164,[100,100]],[170,[65,65]],[177,[112,112]]],2);
    animate(touch,"Opacity",[[137,0],[145,100],[180,100],[190,0]]);
    var cursor=ring(c,960,792,43,3,ink,137,191);
    animate(cursor,"Position",[[137,[1260,910]],[164,[960,792]]]);
    animate(cursor,"Scale",[[164,[100,100]],[170,[65,65]],[177,[112,112]]],2);
    animate(cursor,"Opacity",[[137,0],[145,100],[180,100],[190,0]]);
    solid(c,"Traseu",white,620,18,960,541,211,256);
    var bar=solid(c,"Progres",accent,620,18,650,541,211,256);
    tr(bar,"Anchor Point").setValue([0,9]);
    animate(bar,"Scale",[[211,[1,100]],[246,[100,100]]],2);
    caption(c,"O alegere salvată",52,ink,850,960,443,211,256);
    for(i=0;i<3;i++) {
        a=256+4*i;
        l=ring(c,960,470,140+58*i,9,accent,a,frames);
        animate(l,"Scale",[[a,[4,4]],[a+14,[105,105]],[a+21,[100,100]]],2);
        animate(l,"Opacity",[[a,0],[a+8,100]]);
    }
    var end=caption(c,"Gata!",66,ink,760,960,688,268,frames);
    animate(end,"Opacity",[[268,0],[280,100]]);
    tag(c,0,"Titlu");tag(c,36,"Patru ecrane");tag(c,105,"Apropie ecranul 2");
    tag(c,170,"Contact și confirmare");tag(c,211,"Progres");tag(c,256,"Inele");
    c.openInViewer();
    }
    try { createDemo(); } finally { app.endUndoGroup(); }
}());
