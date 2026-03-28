# Prompt Tuning Guide

## Generator Prompt Variants

### Strict output (no commentary)
Add to generator prompt:
```
IMPORTANT: Output ONLY the code. No explanation, no comments outside the code, no "Here is..." preamble.
```

### Framework-aware generation
Add to generator prompt:
```
Framework: Next.js 14 App Router, TypeScript, Prisma ORM
Follow existing patterns in the codebase. Use existing types from src/types/index.ts.
```

### Test-driven generation
Add to generator prompt:
```
After the implementation, add a test block (using vitest) that covers the main cases.
```

---

## Critic Prompt Variants

### TypeScript-specific
Add to critic prompt:
```
Additional TypeScript criteria:
- Proper typing (no `any` unless justified)
- Null safety (use optional chaining, nullish coalescing)
- Correct async/await patterns
```

### Security-focused (threshold 9)
Add to critic prompt:
```
Security is the top priority. Deduct 3 points for any:
- SQL injection risk
- Missing authentication checks
- Exposed sensitive data in responses
- XSS vulnerabilities
```

### Performance-focused
Add to critic prompt:
```
Performance criteria:
- Database queries: are there N+1 problems?
- Are expensive operations cached or batched?
- Is pagination implemented for list endpoints?
```

---

## Threshold Selection Guide

| Use case | Threshold | Rationale |
|----------|-----------|-----------|
| Quick utility script | 6 | Speed > perfection |
| Feature code | 7 | Production-ready default |
| Auth / payments | 9 | Security-critical |
| Public API endpoint | 8 | External-facing |
| DB migration | 9 | Irreversible operations |

---

## Context Injection Patterns

### Include type definitions
```
Context:
Types (src/types/index.ts):
  type Listing = { id: string; title: string; price: number; ... }
  type User = { id: string; email: string; role: 'user' | 'pro' }
```

### Include related existing code
```
Context:
Existing similar function (src/lib/api.ts):
  export async function fetchListings(...) { ... }

Follow the same pattern for the new function.
```

### Include schema
```
Context:
Prisma schema (relevant models):
  model Listing { id String @id @default(cuid()) ... }
```
