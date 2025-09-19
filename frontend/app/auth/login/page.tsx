import AuthForm from "@/src/components/AuthForm";
import { loginSchema } from "@/src/lib/validators";
export default function LoginPage(){
  return <AuthForm title="Welcome back" submitText="Log in" schema={loginSchema} endpoint="login" />;
}
