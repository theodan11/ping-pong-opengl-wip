#version 330 core
 
in vec3 fragColor;
in vec2 tex_coord;

uniform sampler2D diffuseTex;

out vec4 color;

void main(){
    // color = vec4(fragColor, 1.0);
    color = texture(diffuseTex, tex_coord);
}