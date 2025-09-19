import AuthForm from "@/src/components/AuthForm";
import { signupSchema } from "@/src/lib/validators";
export default function SignupPage(){
  return <AuthForm title="Create your account" submitText="Sign up" schema={signupSchema} endpoint="signup" />;
}
