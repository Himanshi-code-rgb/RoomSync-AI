"use client";

import { useState, useEffect, useRef } from "react";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Badge } from "@/components/ui/badge";
import { Progress } from "@/components/ui/progress";
import { Mic, MicOff, Volume2, SkipForward, CheckCircle, Brain, Zap, Cpu, Star, Sparkles } from "lucide-react";
import { apiClient } from "@/lib/api";
import { toast } from "sonner";
import { useAuth } from "./AuthProvider";

// TypeScript declarations for Web Speech API
declare global {
  interface Window {
    SpeechRecognition: any;
    webkitSpeechRecognition: any;
  }
}

// Voice survey questions - only essential fields for our model
const questions = [
  "What's your preferred sleep schedule? Are you an early bird or night owl?",
  "How would you describe your social energy? Are you more introverted or extroverted?",
  "What are your typical work hours? Do you work a regular 9-to-5 or shift work?",
  "How would you rate your cleanliness standards? Low, medium, or high?",
  "Do you have or plan to have pets? Yes or no?"
];

const personalityTraits = [
  "Extroverted", "Introverted", "Organized", "Creative", "Analytical",
  "Empathetic", "Adventurous", "Calm", "Energetic", "Thoughtful"
];

interface VoiceSurveyProps {
  onSurveyComplete?: () => void;
}

export default function VoiceSurvey({ onSurveyComplete }: VoiceSurveyProps) {
  const { user } = useAuth();
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [createdUserId, setCreatedUserId] = useState<string | null>(null);
  const [currentQuestion, setCurrentQuestion] = useState(0);
  const [isListening, setIsListening] = useState(false);
  const [isSpeaking, setIsSpeaking] = useState(false);
  const [isProcessing, setIsProcessing] = useState(false);
  const [transcript, setTranscript] = useState("");
  const [currentAnswer, setCurrentAnswer] = useState("");
  const [answers, setAnswers] = useState<string[]>([]);
  const [voiceEnabled, setVoiceEnabled] = useState(true);
  const [recognitionError, setRecognitionError] = useState<string>("");
  const [ttsAvailable, setTtsAvailable] = useState(false);
  const [userProfile, setUserProfile] = useState<any>(null);
  const [isLoadingProfile, setIsLoadingProfile] = useState(true);
  const [surveyData, setSurveyData] = useState<{
    sleep_time: string;
    social_level: string;
    work_hours: string;
    cleanliness: string;
    pets: string;
  }>({
    sleep_time: "",
    social_level: "",
    work_hours: "",
    cleanliness: "",
    pets: ""
  });

  const recognitionRef = useRef<any>(null);
  const utteranceRef = useRef<SpeechSynthesisUtterance | null>(null);

  // Check TTS availability
  useEffect(() => {
    if (typeof window !== 'undefined' && 'speechSynthesis' in window) {
      setTtsAvailable(true);
    }
  }, []);

  // Set loading to false when user is available
  useEffect(() => {
    if (user) {
      setIsLoadingProfile(false);
    }
  }, [user]);

  // Initialize speech recognition
  useEffect(() => {
    if (typeof window !== 'undefined' && ('webkitSpeechRecognition' in window || 'SpeechRecognition' in window)) {
      const SpeechRecognition = (window as any).SpeechRecognition || (window as any).webkitSpeechRecognition;
      const recognitionInstance = new SpeechRecognition();
      recognitionInstance.continuous = false;
      recognitionInstance.interimResults = false;
      recognitionInstance.lang = 'en-US';
      recognitionInstance.maxAlternatives = 1;
      
      recognitionInstance.onresult = async (event: any) => {
        const transcript = event.results[0][0].transcript;
        setIsListening(false);
        setIsProcessing(true);
        setTranscript(transcript);
        
        try {
          const processedAnswer = await processVoiceInput(transcript);
          setCurrentAnswer(processedAnswer);
        } catch (error) {
          console.error('Voice processing error:', error);
          setCurrentAnswer(transcript);
        } finally {
          setIsProcessing(false);
        }
      };

      recognitionInstance.onerror = (event: any) => {
        console.log('Speech recognition error:', event.error);
        setIsListening(false);
        setIsProcessing(false);
        
        if (event.error === 'no-speech') {
          setRecognitionError("No speech detected. Please speak clearly and try again.");
        } else if (event.error === 'audio-capture') {
          setRecognitionError("Microphone not found. Please check your microphone connection.");
        } else if (event.error === 'not-allowed') {
          setRecognitionError("Microphone access denied. Please allow microphone access in your browser.");
        } else if (event.error === 'invalid-state') {
          setRecognitionError("Voice recognition is busy. Please wait a moment and try again.");
        } else {
          setRecognitionError("Voice recognition error. Please try again.");
        }
      };

      recognitionInstance.onend = () => {
        if (!isProcessing) {
          setIsListening(false);
        }
      };

      recognitionInstance.onstart = () => {
        setRecognitionError("");
      };

      recognitionRef.current = recognitionInstance;
    } else {
      setVoiceEnabled(false);
      toast.error("Voice recognition not supported in this browser");
    }

    // Cleanup function
    return () => {
      if (recognitionRef.current) {
        try {
          recognitionRef.current.stop();
          recognitionRef.current.abort();
        } catch (error) {
          console.log('Cleanup error:', error);
        }
      }
    };
  }, [isProcessing]);

  const processVoiceInput = async (input: string): Promise<string> => {
    const currentQ = questions[currentQuestion].toLowerCase();
    let enhanced = input.trim();
    
    // Convert to proper sentence case
    enhanced = enhanced.charAt(0).toUpperCase() + enhanced.slice(1).toLowerCase();
    
    // Add period if missing
    if (!enhanced.endsWith('.') && !enhanced.endsWith('!') && !enhanced.endsWith('?')) {
      enhanced += '.';
    }
    
    // Context-aware enhancements based on current question
    if (currentQ.includes('sleep') || currentQ.includes('schedule')) {
              if (enhanced.toLowerCase().includes('early') || enhanced.toLowerCase().includes('morning')) {
          enhanced = `${enhanced} I maintain an early schedule and prefer morning routines.`;
          setSurveyData(prev => ({ ...prev, sleep_time: 'early' }));
        } else if (enhanced.toLowerCase().includes('late') || enhanced.toLowerCase().includes('night')) {
          enhanced = `${enhanced} I tend to stay up late and have a more nocturnal schedule.`;
          setSurveyData(prev => ({ ...prev, sleep_time: 'late' }));
        }
      } else if (currentQ.includes('social') || currentQ.includes('energy')) {
        if (enhanced.toLowerCase().includes('introvert') || enhanced.toLowerCase().includes('quiet')) {
          enhanced = `${enhanced} I prefer a more private living environment with minimal visitors.`;
          setSurveyData(prev => ({ ...prev, social_level: 'introvert' }));
        } else if (enhanced.toLowerCase().includes('extrovert') || enhanced.toLowerCase().includes('social')) {
          enhanced = `${enhanced} I enjoy having friends over and maintaining an active social life at home.`;
          setSurveyData(prev => ({ ...prev, social_level: 'extrovert' }));
        }
      } else if (currentQ.includes('cleanliness') || currentQ.includes('clean')) {
        if (enhanced.toLowerCase().includes('high') || enhanced.toLowerCase().includes('clean')) {
          enhanced = `${enhanced} I maintain high cleanliness standards and prefer a very organized living space.`;
          setSurveyData(prev => ({ ...prev, cleanliness: 'high' }));
        } else if (enhanced.toLowerCase().includes('low') || enhanced.toLowerCase().includes('relaxed')) {
          enhanced = `${enhanced} I have a more relaxed approach to cleanliness and prefer a casual living environment.`;
          setSurveyData(prev => ({ ...prev, cleanliness: 'low' }));
        } else if (enhanced.toLowerCase().includes('medium')) {
          enhanced = `${enhanced} I maintain moderate cleanliness standards and prefer a balanced living environment.`;
          setSurveyData(prev => ({ ...prev, cleanliness: 'medium' }));
        }
              } else if (currentQ.includes('work') || currentQ.includes('hours')) {
        if (enhanced.toLowerCase().includes('9') || enhanced.toLowerCase().includes('five') || enhanced.toLowerCase().includes('regular')) {
          setSurveyData(prev => ({ ...prev, work_hours: '9-5' }));
        } else if (enhanced.toLowerCase().includes('shift') || enhanced.toLowerCase().includes('irregular')) {
          setSurveyData(prev => ({ ...prev, work_hours: 'shift' }));
        }
      } else if (currentQ.includes('pets')) {
        if (enhanced.toLowerCase().includes('yes') || enhanced.toLowerCase().includes('have') || enhanced.toLowerCase().includes('plan')) {
          setSurveyData(prev => ({ ...prev, pets: 'yes' }));
        } else if (enhanced.toLowerCase().includes('no') || enhanced.toLowerCase().includes('not') || enhanced.toLowerCase().includes('don')) {
          setSurveyData(prev => ({ ...prev, pets: 'no' }));
        }
      }
    
    return enhanced;
  };

  const speak = (text: string) => {
    // Check if speech synthesis is available
    if (typeof window === 'undefined') {
      console.log('Window not available (server-side rendering)');
      return;
    }

    if (!ttsAvailable || !('speechSynthesis' in window)) {
      console.log('Speech synthesis not available');
      // Auto-start listening if TTS not supported
      setTimeout(() => {
        if (recognitionRef.current && voiceEnabled) {
          startListening();
        }
      }, 500);
      return;
    }

    try {
      // Cancel any ongoing speech
      window.speechSynthesis.cancel();
      
      const utterance = new SpeechSynthesisUtterance(text);
      utterance.rate = 0.9;
      utterance.pitch = 1.0;
      utterance.volume = 0.8;
      utterance.lang = 'en-US';

      utterance.onstart = () => {
        setIsSpeaking(true);
      };

      utterance.onend = () => {
        setIsSpeaking(false);
        // Auto-start listening after AI finishes speaking
        setTimeout(() => {
          if (recognitionRef.current && voiceEnabled) {
            startListening();
          }
        }, 500); // Small delay to ensure speech is completely finished
      };

      utterance.onerror = (event) => {
        console.log('Speech synthesis error occurred, but continuing...');
        setIsSpeaking(false);
        // Auto-start listening even if TTS fails
        setTimeout(() => {
          if (recognitionRef.current && voiceEnabled) {
            startListening();
          }
        }, 500);
      };

      // Try to speak
      window.speechSynthesis.speak(utterance);
      utteranceRef.current = utterance;
      
    } catch (error) {
      console.log('Speech synthesis failed, but continuing...');
      setIsSpeaking(false);
      // Auto-start listening even if TTS fails
      setTimeout(() => {
        if (recognitionRef.current && voiceEnabled) {
          startListening();
        }
      }, 500);
    }
  };

  const stopListening = () => {
    if (recognitionRef.current && isListening) {
      try {
        recognitionRef.current.stop();
        setIsListening(false);
      } catch (error) {
        console.log('Stop listening error:', error);
        setIsListening(false);
      }
    }
  };

  const startListening = () => {
    if (recognitionRef.current && voiceEnabled && !isListening) {
      try {
        // Stop any existing recognition first
        stopListening();
        // Small delay to ensure it's fully stopped
        setTimeout(() => {
          try {
            recognitionRef.current.start();
            setIsListening(true);
            setTranscript("");
            setCurrentAnswer("");
            setRecognitionError("");
          } catch (startError) {
            console.log('Start error after stop:', startError);
            setIsListening(false);
            setRecognitionError("Failed to start voice recognition");
          }
        }, 200);
      } catch (error) {
        console.log('Speech recognition start error:', error);
        setIsListening(false);
        setRecognitionError("Failed to start voice recognition");
      }
    }
  };

  const nextQuestion = () => {
    const newAnswers = [...answers, currentAnswer];
    setAnswers(newAnswers);
    setCurrentAnswer("");
    
    if (currentQuestion + 1 >= questions.length) {
      submitSurvey();
    } else {
      setCurrentQuestion(currentQuestion + 1);
      // Auto-speak the next question after a short delay
      setTimeout(() => speak(questions[currentQuestion + 1]), 1000);
    }
  };

  const submitSurvey = async () => {
    if (!user?.id) {
      toast.error("Please log in to create your profile");
      return;
    }

    setIsSubmitting(true);
    try {
      // Create user profile with logged-in user's name
      const userData: Record<string, any> = {
        name: user.name || user.email, // Use logged-in user's name
        email: user.email,
        voice_data: JSON.stringify({
          answers: answers,
          current_answer: currentAnswer
        })
      };

      // Add optional fields only if they have values
      if (surveyData.sleep_time) userData.sleep_time = surveyData.sleep_time;
      if (surveyData.social_level) userData.social_level = surveyData.social_level;
      if (surveyData.work_hours) userData.work_hours = surveyData.work_hours;
      if (surveyData.cleanliness) userData.cleanliness = surveyData.cleanliness;
      if (surveyData.pets) userData.pets = surveyData.pets;

      // Update existing user profile instead of creating new one
      const updatedProfile = await apiClient.updateUser(user.id.toString(), userData);
      setUserProfile(updatedProfile);
      setCreatedUserId(updatedProfile.id);
      toast.success("Profile updated successfully!");
      
      // Call the completion callback
      if (onSurveyComplete) {
        onSurveyComplete();
      }
    } catch (error) {
      toast.error("Failed to create profile. Please try again.");
      console.error("Error updating user:", error);
    } finally {
      setIsSubmitting(false);
    }
  };

  useEffect(() => {
    // Auto-speak the first question when component mounts
    if (currentQuestion === 0) {
      // Wait for speech synthesis to be ready
      setTimeout(() => {
        if (ttsAvailable && typeof window !== 'undefined' && 'speechSynthesis' in window) {
          // Check if speech synthesis is ready
          if (window.speechSynthesis.getVoices().length > 0) {
            speak(questions[0]);
          } else {
            // Wait for voices to load
            window.speechSynthesis.onvoiceschanged = () => {
              speak(questions[0]);
            };
          }
        } else {
          // If no TTS, just start listening
          setTimeout(() => {
            if (recognitionRef.current && voiceEnabled) {
              startListening();
            }
          }, 500);
        }
      }, 1500);
    }
  }, [ttsAvailable]);

  // Show loading state while checking profile
  if (isLoadingProfile) {
    return (
      <div className="flex items-center justify-center p-8">
        <Card className="w-full max-w-md">
          <CardContent className="p-8 text-center">
            <div className="w-16 h-16 bg-gradient-to-r from-primary to-primary/70 rounded-full flex items-center justify-center mx-auto mb-4">
              <div className="w-8 h-8 border-2 border-white border-t-transparent rounded-full animate-spin"></div>
            </div>
            <CardTitle className="text-xl font-semibold mb-2">
              Loading Voice Survey
            </CardTitle>
            <CardDescription>
              Preparing AI voice assessment for you...
            </CardDescription>
          </CardContent>
        </Card>
      </div>
    );
  }

  if (createdUserId) {
    return (
      <div className="flex items-center justify-center p-8">
        <Card className="w-full max-w-2xl">
          <CardHeader className="text-center">
            <div className="flex items-center justify-center gap-3 mb-4">
              <div className="w-12 h-12 bg-gradient-to-r from-green-500 to-emerald-500 rounded-full flex items-center justify-center">
                <CheckCircle className="h-6 w-6 text-white" />
              </div>
            </div>
            <CardTitle className="text-3xl font-bold bg-gradient-to-r from-green-600 to-emerald-600 bg-clip-text text-transparent">
              Profile Updated Successfully!
            </CardTitle>
            <CardDescription className="text-lg mt-2">
              Your roommate profile has been updated using AI voice assessment.
            </CardDescription>
          </CardHeader>
          <CardContent className="space-y-6">
            <div className="bg-gradient-to-r from-green-500/10 to-emerald-500/10 border border-green-500/20 rounded-xl p-6">
              <div className="text-sm font-semibold text-green-600 dark:text-green-400 mb-3">Your Profile Summary:</div>
              <div className="grid grid-cols-1 gap-3 text-sm">
                <div className="flex justify-between">
                  <span className="text-muted-foreground">Name:</span>
                  <span className="font-medium">{user?.name || user?.email}</span>
                </div>
                <div className="flex justify-between">
                  <span className="text-muted-foreground">Sleep Schedule:</span>
                  <span className="font-medium">{surveyData.sleep_time || "Not set"}</span>
                </div>
                <div className="flex justify-between">
                  <span className="text-muted-foreground">Social Level:</span>
                  <span className="font-medium">{surveyData.social_level || "Not set"}</span>
                </div>
                <div className="flex justify-between">
                  <span className="text-muted-foreground">Work Hours:</span>
                  <span className="font-medium">{surveyData.work_hours || "Not set"}</span>
                </div>
                <div className="flex justify-between">
                  <span className="text-muted-foreground">Cleanliness:</span>
                  <span className="font-medium">{surveyData.cleanliness || "Not set"}</span>
                </div>
                <div className="flex justify-between">
                  <span className="text-muted-foreground">Pets:</span>
                  <span className="font-medium">{surveyData.pets || "Not set"}</span>
                </div>
              </div>
            </div>
            <div className="flex gap-3">
              <Button
                onClick={() => {
                  setCreatedUserId(null);
                  setCurrentQuestion(0);
                  setSurveyData({
                    sleep_time: "",
                    social_level: "",
                    work_hours: "",
                    cleanliness: "",
                    pets: ""
                  });
                  setAnswers([]);
                  setCurrentAnswer("");
                }}
                variant="outline"
                className="flex-1"
              >
                Start New Survey
              </Button>
              <Button 
                onClick={() => {
                  if (onSurveyComplete) {
                    onSurveyComplete();
                  }
                }}
                className="flex-1 bg-gradient-to-r from-primary to-primary/70 hover:from-primary/90 hover:to-primary/80"
              >
                Find Matches
              </Button>
            </div>
          </CardContent>
        </Card>
      </div>
    );
  }

  if (!voiceEnabled) {
    return (
      <div className="flex items-center justify-center p-8">
        <Card className="w-full max-w-2xl">
          <CardHeader className="text-center">
            <CardTitle className="text-destructive text-2xl">Voice Not Supported</CardTitle>
            <CardDescription className="text-lg">
              Your browser doesn't support voice recognition. Please use a modern browser like Chrome or Edge.
            </CardDescription>
          </CardHeader>
        </Card>
      </div>
    );
  }

  const progress = ((currentQuestion + 1) / questions.length) * 100;

  return (
    <div className="flex items-center justify-center p-8">
      {/* Animated Background */}
      <div className="absolute inset-0 overflow-hidden">
        <div className="absolute top-1/4 left-1/4 w-96 h-96 bg-primary/10 rounded-full blur-3xl animate-pulse"></div>
        <div className="absolute bottom-1/4 right-1/4 w-96 h-96 bg-primary/10 rounded-full blur-3xl animate-pulse" style={{ animationDelay: '1s' }}></div>
        <div className="absolute top-1/2 left-1/2 transform -translate-x-1/2 -translate-y-1/2 w-64 h-64 bg-primary/10 rounded-full blur-3xl animate-pulse" style={{ animationDelay: '2s' }}></div>
      </div>
      
      <div className="relative w-full max-w-4xl">
        <Card className="shadow-2xl border-0 bg-card/90 backdrop-blur-sm">
          <CardHeader className="text-center pb-8">
            <div className="flex items-center justify-center gap-4 mb-6">
              <div className="w-16 h-16 bg-gradient-to-r from-primary to-primary/70 rounded-2xl flex items-center justify-center shadow-lg">
                <Brain className="w-8 h-8 text-white" />
              </div>
              <div className="flex flex-col gap-2">
                <Badge className="bg-gradient-to-r from-primary to-primary/70 text-white border-0 px-4 py-1">
                  <Sparkles className="w-3 h-3 mr-1" />
                  AI Voice Assessment
                </Badge>
                <Badge variant="secondary" className="text-xs">
                  <Cpu className="w-3 h-3 mr-1" />
                  Smart Processing
                </Badge>
              </div>
            </div>
            <CardTitle className="text-4xl font-bold bg-gradient-to-r from-primary to-primary/70 bg-clip-text text-transparent mb-4">
              AI Voice Assessment
            </CardTitle>
            <CardDescription className="text-xl mb-6">
              Question {currentQuestion + 1} of {questions.length} • Let's find your perfect match through AI
            </CardDescription>
            <div className="max-w-2xl mx-auto">
              <Progress value={progress} className="h-3 bg-gray-200" />
              <div className="flex justify-between mt-3 text-sm text-gray-600 font-medium">
                <span>AI Assessment Progress</span>
                <span>{Math.round(progress)}% Complete</span>
              </div>
            </div>
          </CardHeader>
          
          <CardContent className="p-8 text-center">
            {/* AI Avatar */}
            <div className="flex justify-center mb-12">
              <div className="relative">
                <div className={`w-40 h-40 rounded-full bg-gradient-to-r from-purple-500 to-pink-500 flex items-center justify-center shadow-2xl ${
                  isSpeaking ? 'animate-pulse scale-105' : 'hover:scale-105'
                } transition-all duration-300`}>
                  {isSpeaking ? (
                    <div className="flex gap-2">
                      <div className="w-3 h-12 bg-white rounded-full animate-pulse"></div>
                      <div className="w-3 h-12 bg-white rounded-full animate-pulse" style={{ animationDelay: '0.1s' }}></div>
                      <div className="w-3 h-12 bg-white rounded-full animate-pulse" style={{ animationDelay: '0.2s' }}></div>
                      <div className="w-3 h-12 bg-white rounded-full animate-pulse" style={{ animationDelay: '0.3s' }}></div>
                    </div>
                  ) : (
                    <Volume2 className="w-16 h-16 text-white" />
                  )}
                </div>
                {isSpeaking && (
                  <div className="absolute -inset-4 rounded-full border-4 border-purple-300/50 animate-ping"></div>
                )}
                <div className="absolute -top-2 -right-2">
                  <Badge className="bg-gradient-to-r from-purple-500 to-pink-500 text-white border-0 shadow-lg animate-pulse">
                    <Star className="w-3 h-3 mr-1" />
                    AI
                  </Badge>
                </div>
              </div>
            </div>

            {/* Question Display */}
            <div className="mb-10">
              <Card className="bg-gradient-to-r from-purple-50 to-pink-50 border-purple-200 p-8 max-w-3xl mx-auto shadow-lg">
                <div className="text-2xl text-gray-800 leading-relaxed font-medium">
                  {questions[currentQuestion]}
                </div>
              </Card>
            </div>

            {/* Answer Display */}
            {currentAnswer && (
              <div className="mb-8">
                <Card className="bg-gradient-to-r from-green-50 to-emerald-50 border-green-200 p-6 max-w-2xl mx-auto shadow-lg">
                  <div className="flex items-start gap-4">
                    <div className="w-8 h-8 bg-green-500/20 rounded-full flex items-center justify-center flex-shrink-0 mt-1">
                      <Mic className="w-4 h-4 text-green-600" />
                    </div>
                    <div className="flex-1">
                      <p className="text-gray-800 italic text-lg leading-relaxed">"{currentAnswer}"</p>
                      {isProcessing && (
                        <p className="text-sm text-gray-500 mt-2">
                          Processing with AI...
                        </p>
                      )}
                    </div>
                  </div>
                </Card>
              </div>
            )}

            {/* Voice Controls */}
            <div className="flex flex-col sm:flex-row justify-center gap-6 mb-8">
              <Button
                variant={isListening ? "default" : "outline"}
                size="lg"
                onClick={startListening}
                disabled={isSpeaking || isListening || isProcessing}
                className={`h-14 px-8 text-lg font-semibold ${
                  isListening 
                    ? "bg-gradient-to-r from-red-500 to-pink-500 hover:from-red-600 hover:to-pink-600 animate-pulse" 
                    : "bg-gradient-to-r from-purple-500 to-pink-500 hover:from-purple-600 hover:to-pink-600"
                } transition-all duration-300 shadow-lg hover:shadow-xl`}
              >
                {isListening ? (
                  <>
                    <MicOff className="w-6 h-6 mr-3" />
                    Listening...
                  </>
                ) : isProcessing ? (
                  <>
                    <div className="w-6 h-6 mr-3 border-2 border-white border-t-transparent rounded-full animate-spin" />
                    Processing...
                  </>
                ) : (
                  <>
                    <Mic className="w-6 h-6 mr-3" />
                    Start Voice Recording
                  </>
                )}
              </Button>

              {currentAnswer && !isProcessing && (
                <Button
                  size="lg"
                  onClick={nextQuestion}
                  className="h-14 px-8 text-lg font-semibold bg-gradient-to-r from-green-500 to-emerald-500 hover:from-green-600 hover:to-emerald-600 shadow-lg hover:shadow-xl transition-all duration-300"
                >
                  {currentQuestion + 1 >= questions.length ? (
                    <>
                      <CheckCircle className="w-6 h-6 mr-3" />
                      Complete Assessment
                    </>
                  ) : (
                    <>
                      <SkipForward className="w-6 h-6 mr-3" />
                      Next Question
                    </>
                  )}
                </Button>
              )}
            </div>

            {/* Error Display */}
            {recognitionError && (
              <div className="mb-6">
                <Card className="bg-red-50 border-red-200 p-4 max-w-xl mx-auto shadow-lg">
                  <div className="flex items-center gap-3">
                    <div className="w-8 h-8 bg-red-500/20 rounded-full flex items-center justify-center">
                      <MicOff className="w-4 h-4 text-red-600" />
                    </div>
                    <div className="flex-1">
                      <p className="text-red-700 font-medium">{recognitionError}</p>
                      <p className="text-sm text-red-600 mt-1">
                        Make sure you're speaking clearly and your microphone is working.
                      </p>
                    </div>
                  </div>
                </Card>
              </div>
            )}

            {/* Status Card */}
            <Card className="bg-gradient-to-r from-gray-50 to-gray-100 border-gray-200 p-6 max-w-xl mx-auto shadow-lg">
              <div className="flex items-center justify-center gap-4">
                <div className={`w-4 h-4 rounded-full ${
                  isSpeaking ? 'bg-blue-500 animate-pulse' :
                  isListening ? 'bg-red-500 animate-pulse' :
                  isProcessing ? 'bg-yellow-500 animate-pulse' :
                  currentAnswer ? 'bg-green-500' : 'bg-gray-400'
                }`}></div>
                <p className="text-gray-700 text-lg font-medium">
                  {isSpeaking ? "AI is speaking..." :
                   isListening ? "Speak now, I'm listening..." :
                   isProcessing ? "Processing with AI..." :
                   currentAnswer ? "Review your answer and continue" :
                   "Click the microphone to start recording"}
                </p>
              </div>
            </Card>
          </CardContent>
        </Card>
      </div>
    </div>
  );
} 