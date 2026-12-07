total_chocolates = 97

chocolates_per_box = 12
full_boxes = total_chocolates // chocolates_per_box
left_over = total_chocolates % chocolates_per_box
total_boxes  = (total_chocolates + chocolates_per_box - 1) // chocolates_per_box

print(full_boxes, left_over, total_boxes)