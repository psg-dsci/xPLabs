import { z } from "zod";
export const signupSchema = z.object({
  email: z.string().email(),
  password: z.string().min(8, "Min 8 chars"),
});
export const loginSchema = signupSchema;
export type SignupInput = z.infer<typeof signupSchema>;
export type LoginInput = z.infer<typeof loginSchema>;
