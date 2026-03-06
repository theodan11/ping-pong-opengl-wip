#version 330 core

layout (location = 0) in vec3 apos;
layout (location = 1) in vec2 atexCord;
layout (location = 2) in vec3 aNorm;

uniform mat4 projection;
uniform mat4 view;
uniform mat4 model;


out vec3 fragColor;
out vec2 tex_coord;


void main(){
    gl_Position = projection * view * model *  vec4(apos, 1.0);
    fragColor = aNorm;
    tex_coord  = atexCord;
}