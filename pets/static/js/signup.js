function toggleSignup(){
	document.getElementById("login-toggle").style.backgroundColor="#001f3e";
	 document.getElementById("login-toggle").style.color="#87CEEB";
	 document.getElementById("signup-toggle").style.backgroundColor="#87CEEB";
	 document.getElementById("signup-toggle").style.color="#001f3e";
	 document.getElementById("login-form").style.display="none";
	 document.getElementById("signup-form").style.display="block";
 }
 
 function toggleLogin(){
	 document.getElementById("login-toggle").style.backgroundColor="#87CEEB";
	 document.getElementById("login-toggle").style.color="#001f3e";
	 document.getElementById("signup-toggle").style.backgroundColor="#001f3e";
	 document.getElementById("signup-toggle").style.color="#87CEEB";
	 document.getElementById("signup-form").style.display="none";
	 document.getElementById("login-form").style.display="block";
 }
 