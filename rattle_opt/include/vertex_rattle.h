#ifndef VERTEX_RATTLE_H
#define VERTEX_RATTLE_H

#include <stddef.h>
#include <stdint.h>

#ifdef __cplusplus
extern "C" {
#endif

/*
 * Preconditions:
 * - first and second are sorted in non-decreasing order.
 * - out_len >= first_len + second_len, non-aliasing.
 * Merges first and second numerically into out[0..first_len+second_len].
 */
size_t vertex_rattle_merge_ordered_base(
    const uint32_t *first_ptr, size_t first_len,
    const uint32_t *second_ptr, size_t second_len,
    uint32_t *out_ptr, size_t out_len);

/*
 * Preconditions:
 * - tags_len < 1000000 and out_len >= tags_len, non-aliasing.
 * Collects 1-based line numbers where tags[i] is 1 or 2 into out[0..count] in ascending order.
 */
size_t vertex_rattle_find_markers_base(
    const uint32_t *tags_ptr, size_t tags_len,
    uint32_t *scratch_l_ptr, size_t scratch_l_len,
    uint32_t *scratch_r_ptr, size_t scratch_r_len,
    uint32_t *out_ptr, size_t out_len);

size_t vertex_rattle_find_markers_opt(
    const uint32_t *tags_ptr, size_t tags_len,
    uint32_t *out_ptr, size_t out_len);

#ifdef __cplusplus
}
#endif

#endif /* VERTEX_RATTLE_H */
