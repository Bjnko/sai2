#include "warp_kernel.h"

void apply_weighted_delta_f32(float *disp, const float *weight, int count, float delta) {
    if (!disp || !weight || count <= 0) {
        return;
    }
    int i;
    for (i=0; i < count; ++i) {
        disp[i] += weight[i] * delta;
    }
}