(fn EvaluateGameOver ()
 (if (or (Class|BPPlayer|GetIsDead (Variables|Default|GetPlayerReference)) (<= (Class|BPPlayer|GetHealth (Variables|Default|GetPlayerReference)) 0.0))
  (CallFunction|ShowGameOver)))
