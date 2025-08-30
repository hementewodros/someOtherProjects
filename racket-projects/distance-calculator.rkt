(define-structure point (x y)) (define (distance p1 p2)
  (sqrt (+ (sqr (- (point-x p1) (point-x p2))) 
           (sqr (- (point-y p1) (point-y p2))))))
