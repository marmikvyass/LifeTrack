
import { useState } from "react";
import { Alert, ActivityIndicator } from "react-native";
import {
  View,
  Text,
  TextInput,
  Pressable,
  StyleSheet,
  KeyboardAvoidingView,
  Platform,
  ScrollView,
} from "react-native";
import { LinearGradient } from "expo-linear-gradient";
import { Link } from "expo-router";
import { COLORS, SPACING, RADIUS } from "../../constants/themes";
import { registerUser } from "@/services/auth_service";

export default function RegisterScreen() {
  const [email, setEmail] = useState("");
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [showPassword, setShowPassword] = useState(false);
  const [rememberMe, setRememberMe] = useState(true);
  const [loading, setLoading] = useState(false);
  
  const handleRegister = async()=>{
    if(!username.trim() || !email.trim() || !password){
      Alert.alert("Missing fields", "Please complete all fields.");
      return;
    }

    if (password.length < 8){
      Alert.alert("Invalid password", "Password must be at least 8 characters.");
      return;
    }

    try{
      setLoading(true);

      const user = await registerUser(
        {
          username : username.trim(),
          email : email.trim(),
          password
        }
      )

      Alert.alert(
        'Account created',
        `Welcome to Lifetrack,  ${user.username}`
      )
    }

    catch(error){
      Alert.alert(
        "Registration failed",
        error instanceof Error ? error.message : "Something went wrong."
      )
    }

    finally{
      setLoading(false)
    }
  }

  

  return (
    <KeyboardAvoidingView
      style={styles.container}
      behavior={Platform.OS === "ios" ? "padding" : undefined}
    >
      <ScrollView
        contentContainerStyle={styles.content}
        keyboardShouldPersistTaps="handled"
        showsVerticalScrollIndicator={false}
      >
        {/* Decorative circles */}
        <View style={styles.circleTop} />
        <View style={styles.circleBottom} />

        {/* Header */}
        <View style={styles.header}>
          

          {/* <View style={styles.themeButton}>
            <Text style={styles.themeIcon}>☾</Text>
          </View> */}
        </View>

        {/* Welcome */}
        <View style={styles.welcome}>
          <View style={styles.logoLarge}>
            <LinearGradient
              colors={["#FFFFFF", "#DCE9FF"]}
              style={styles.logoLargeGradient}
            >
              <Text style={styles.largeLogoText}>L</Text>
            </LinearGradient>
          </View>

          <Text style={styles.title}>Take control of your day.</Text>
          <Text style={styles.subtitle}>
            Register to start your journey
          </Text>
        </View>

        {/* Form */}
        
        <View style={styles.form}>

          <Text style={styles.label}>Username</Text>

          <View style={styles.inputContainer}>
            <Text style={styles.inputIcon}>✉</Text>
            <TextInput
              style={styles.input}
              placeholder="captain_america"
              placeholderTextColor={COLORS.textSecondary}
              value={username}
              onChangeText={setUsername}
              autoCapitalize="none"
              autoCorrect={false}
            />
          </View>

          <Text style={styles.label}>Email address</Text>

          <View style={styles.inputContainer}>
            <Text style={styles.inputIcon}>✉</Text>
            <TextInput
              style={styles.input}
              placeholder="you@example.com"
              placeholderTextColor={COLORS.textSecondary}
              value={email}
              onChangeText={setEmail}
              keyboardType="email-address"
              autoCapitalize="none"
              autoCorrect={false}
            />
          </View>

          <Text style={styles.label}>Password</Text>

          <View style={styles.inputContainer}>
            <Text style={styles.inputIcon}>▣</Text>

            <TextInput
              style={styles.input}
              placeholder="Enter your password"
              placeholderTextColor={COLORS.textSecondary}
              value={password}
              onChangeText={setPassword}
              secureTextEntry={!showPassword}
              autoCapitalize="none"
            />

            <Pressable onPress={() => setShowPassword(!showPassword)}>
              <Text style={styles.showPassword}>
                {showPassword ? "Hide" : "Show"}
              </Text>
            </Pressable>
          </View>

          {/* Remember and forgot password */}
          <View style={styles.options}>
            <Pressable
              style={styles.rememberContainer}
              onPress={() => setRememberMe(!rememberMe)}
            >
              <View
                style={[
                  styles.checkbox,
                  rememberMe && styles.checkboxActive,
                ]}
              >
                {rememberMe && <Text style={styles.checkmark}>✓</Text>}
              </View>

              <Text style={styles.rememberText}>Remember me</Text>
            </Pressable>

          </View>

          {/* Register button */}
          <Pressable onPress={handleRegister} style={styles.buttonWrapper}>
            <LinearGradient
              colors={["#2587FF", "#1748D8", "#4538E8"]}
              start={{ x: 0, y: 0 }}
              end={{ x: 1, y: 0 }}
              style={styles.loginButton}
            >
              <Text style={styles.loginButtonText}>Register</Text>
              <View style={styles.arrowCircle}>
                <Text style={styles.arrow}>→</Text>
              </View>
            </LinearGradient>
          </Pressable>
        </View>

        {/* Footer */}
        <View style={styles.footer}>
          <Text style={styles.footerText}>
            Already have an account?{" "}
          </Text>

          <Link href="../auth/login" asChild>
            <Pressable>
              <Text style={styles.registerText}>Login</Text>
            </Pressable>
          </Link>
        </View>

        <Text style={styles.bottomText}>
          PLAN  •  TRACK  •  GROW
        </Text>
      </ScrollView>
    </KeyboardAvoidingView>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: COLORS.background,
  },
  content: {
    flexGrow: 1,
    justifyContent: "center",
    paddingHorizontal: SPACING.lg,
    paddingTop: 55,
    paddingBottom: 35,
    overflow: "hidden",
  },
  circleTop: {
    position: "absolute",
    width: 230,
    height: 230,
    borderRadius: 115,
    borderWidth: 18,
    borderColor: "#D5E3FF",
    top: -145,
    left: -125,
  },
  circleBottom: {
    position: "absolute",
    width: 210,
    height: 210,
    borderRadius: 105,
    borderWidth: 16,
    borderColor: "#D5E3FF",
    bottom: -140,
    right: -120,
  },
  header: {
    flexDirection: "row",
    justifyContent: "space-between",
    alignItems: "center",
    marginBottom: 0,
  },
  brandContainer: {
    flexDirection: "row",
    alignItems: "center",
    gap: 10,
  },
  logo: {
    width: 38,
    height: 38,
    borderRadius: 13,
    justifyContent: "center",
    alignItems: "center",
  },
  logoText: {
    color: "#FFFFFF",
    fontSize: 23,
    fontWeight: "900",
  },
  brand: {
    color: COLORS.text,
    fontSize: 15,
    fontWeight: "900",
    letterSpacing: 2,
  },
  themeButton: {
    width: 45,
    height: 45,
    borderRadius: 16,
    backgroundColor: "#F5F8FF",
    alignItems: "center",
    justifyContent: "center",
    elevation: 5,
    shadowColor: "#8AADEB",
    shadowOpacity: 0.25,
    shadowRadius: 8,
    shadowOffset: { width: 0, height: 4 },
  },
  themeIcon: {
    fontSize: 24,
    color: COLORS.text,
  },
  welcome: {
    alignItems: "center",
    marginBottom: 15,
  },
  logoLarge: {
    width: 100,
    height: 100,
    borderRadius: 38,
    padding: 5,
    backgroundColor: "#EAF1FF",
    marginBottom: 15,
    elevation: 10,
    shadowColor: "#7397D5",
    shadowOpacity: 0.25,
    shadowRadius: 15,
    shadowOffset: { width: 0, height: 8 },
  },
  logoLargeGradient: {
    flex: 1,
    borderRadius: 32,
    justifyContent: "center",
    alignItems: "center",
  },
  largeLogoText: {
    fontSize: 72,
    fontWeight: "900",
    color: "#1765F5",
  },
  title: {
    color: COLORS.text,
    fontSize: 32,
    fontWeight: "900",
    letterSpacing: -0.8,
  },
  subtitle: {
    color: COLORS.textSecondary,
    fontSize: 14,
    letterSpacing: 2,
    marginTop: 9,
    textAlign: "center",
  },
  form: {
    gap: 13,
  },
  label: {
    color: COLORS.text,
    fontSize: 14,
    fontWeight: "700",
    marginTop: 5,
  },
  inputContainer: {
    flexDirection: "row",
    alignItems: "center",
    backgroundColor: "#F3F7FF",
    borderRadius: RADIUS.lg,
    borderWidth: 1.5,
    borderColor: "#FFFFFF",
    paddingHorizontal: 18,
    minHeight: 66,
    elevation: 6,
    shadowColor: "#8CA9D8",
    shadowOpacity: 0.20,
    shadowRadius: 10,
    shadowOffset: { width: 0, height: 5 },
  },
  inputIcon: {
    fontSize: 22,
    color: COLORS.textSecondary,
    marginRight: 15,
  },
  input: {
    flex: 1,
    color: COLORS.text,
    fontSize: 15,
    paddingVertical: 15,
  },
  showPassword: {
    color: COLORS.primary,
    fontWeight: "700",
    paddingLeft: 8,
  },
  options: {
    flexDirection: "row",
    justifyContent: "space-between",
    alignItems: "center",
    marginTop: 8,
    marginBottom: 12,
  },
  rememberContainer: {
    flexDirection: "row",
    alignItems: "center",
    gap: 9,
  },
  checkbox: {
    width: 23,
    height: 23,
    borderRadius: 6,
    borderWidth: 1.5,
    borderColor: COLORS.textSecondary,
    justifyContent: "center",
    alignItems: "center",
  },
  checkboxActive: {
    backgroundColor: COLORS.primary,
    borderColor: COLORS.primary,
  },
  checkmark: {
    color: "#FFFFFF",
    fontWeight: "900",
  },
  rememberText: {
    color: COLORS.text,
    fontSize: 13,
  },
  forgotText: {
    color: COLORS.primary,
    fontWeight: "700",
    fontSize: 13,
  },
  buttonWrapper: {
    borderRadius: 30,
    elevation: 10,
    shadowColor: "#1765F5",
    shadowOpacity: 0.35,
    shadowRadius: 13,
    shadowOffset: { width: 0, height: 7 },
    marginTop: 5,
  },
  loginButton: {
    height: 70,
    borderRadius: 30,
    justifyContent: "center",
    alignItems: "center",
    position: "relative",
    borderWidth: 1,
    borderColor: "#FFFFFF",
  },
  loginButtonText: {
    color: "#FFFFFF",
    fontSize: 21,
    fontWeight: "800",
  },
  arrowCircle: {
    position: "absolute",
    right: 12,
    width: 47,
    height: 47,
    borderRadius: 24,
    backgroundColor: "rgba(255,255,255,0.20)",
    justifyContent: "center",
    alignItems: "center",
  },
  arrow: {
    color: "#FFFFFF",
    fontSize: 29,
  },
  footer: {
    flexDirection: "row",
    justifyContent: "center",
    marginTop: 20,
  },
  footerText: {
    color: COLORS.textSecondary,
    fontSize: 14,
  },
  registerText: {
    color: COLORS.primary,
    fontSize: 14,
    fontWeight: "800",
  },
  bottomText: {
    color: COLORS.textSecondary,
    textAlign: "center",
    fontSize: 10,
    letterSpacing: 3,
    fontWeight: "700",
    marginTop: 20,
  },
});
