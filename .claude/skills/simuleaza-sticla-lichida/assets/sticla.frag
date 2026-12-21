#version 300 es
precision highp float;
uniform sampler2D uBack;
uniform vec2 uSize, uCenter, uHalf;
uniform float uRadius, uBand, uBend, uSplit, uRim, uDim;
out vec4 outColor;

// Distanță semnată în pixeli până la muchia unui dreptunghi rotunjit.
float edge(vec2 p) {
    float r=clamp(uRadius,0.0,min(uHalf.x,uHalf.y));
    vec2 q=abs(p)-uHalf+vec2(r);
    return length(max(q,0.0))+min(max(q.x,q.y),0.0)-r;
}
vec3 readBack(vec2 xy) {
    return textureLod(uBack,clamp(xy,vec2(.5),uSize-.5)/uSize,0.0).rgb;
}
void main() {
    vec2 xy=gl_FragCoord.xy, p=xy-uCenter;
    float d=edge(p);
    vec3 base=readBack(xy);
    float cover=1.0-smoothstep(-.7,.7,d);
    if(cover<=0.0) {outColor=vec4(base,1.0);return;}
    vec2 dx=vec2(.5,0.0);
    vec2 g=vec2(edge(p+dx)-edge(p-dx),edge(p+dx.yx)-edge(p-dx.yx));
    vec2 n=g/max(.0001,length(g));
    float b=clamp(uBand,1.0,max(1.0,min(uHalf.x,uHalf.y)));
    float roll=1.0-smoothstep(0.0,b,-d);
    vec2 ray=xy-n*roll*uBend;
    vec2 delta=n*uSplit*roll*roll;
    vec3 glass=vec3(readBack(ray+delta).r,readBack(ray).g,readBack(ray-delta).b);
    float light=dot(n,normalize(vec2(-.65,.85)));
    float spec=pow(max(0.0,light),4.0)+.38*pow(max(0.0,-light),5.0);
    float line=exp(-abs(d+.9)*.95);
    glass*=1.0-clamp(uDim,0.0,1.0);
    glass+=uRim*((.15+.85*spec)*line+.18*roll*spec);
    outColor=vec4(mix(base,clamp(glass,0.0,1.0),cover),1.0);
}
