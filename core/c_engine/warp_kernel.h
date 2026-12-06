#ifndef WARP_KERNEL_H
#define WARP_KERNEL_H

#ifdef __cplusplus
extern "C" {
#endif

void apply_weighted_delta_f32(float *disp, const float *weight, int count, float delta);

#ifdef __cplusplus
}
#endif

#endif /* WARP_KERNEL_H */
