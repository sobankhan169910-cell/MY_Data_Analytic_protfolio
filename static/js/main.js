const menuButton = document.querySelector(".menu-toggle");
const navigation = document.querySelector("#primary-navigation");

if (menuButton && navigation) {
  menuButton.addEventListener("click", () => {
    const isExpanded = menuButton.getAttribute("aria-expanded") === "true";
    menuButton.setAttribute("aria-expanded", String(!isExpanded));
    navigation.classList.toggle("is-open", !isExpanded);
  });

  navigation.addEventListener("click", (event) => {
    if (event.target instanceof HTMLAnchorElement && window.matchMedia("(max-width: 600px)").matches) {
      menuButton.setAttribute("aria-expanded", "false");
      navigation.classList.remove("is-open");
    }
  });

  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && menuButton.getAttribute("aria-expanded") === "true") {
      menuButton.setAttribute("aria-expanded", "false");
      navigation.classList.remove("is-open");
      menuButton.focus();
    }
  });
}

const revealElements = document.querySelectorAll(
  ".section-heading, .about-copy, .skill-group, .project-card, .services-intro, .service-card, .contact-panel",
);
const prefersReducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

if ("IntersectionObserver" in window && !prefersReducedMotion) {
  const revealObserver = new IntersectionObserver((entries, observer) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add("is-visible");
        observer.unobserve(entry.target);
      }
    });
  }, { threshold: 0.12 });

  revealElements.forEach((element) => {
    element.classList.add("reveal");
    revealObserver.observe(element);
  });

  const counters = document.querySelectorAll("[data-count]");
  const counterObserver = new IntersectionObserver((entries, observer) => {
    entries.forEach((entry) => {
      if (!entry.isIntersecting) return;

      const counter = entry.target;
      const total = Number(counter.dataset.count);
      const suffix = counter.dataset.suffix || "";
      const start = performance.now();
      const duration = 850;

      const updateCounter = (now) => {
        const progress = Math.min((now - start) / duration, 1);
        const eased = 1 - Math.pow(1 - progress, 3);
        counter.textContent = `${Math.round(total * eased)}${suffix}`;
        if (progress < 1) requestAnimationFrame(updateCounter);
      };

      requestAnimationFrame(updateCounter);
      observer.unobserve(counter);
    });
  }, { threshold: 0.7 });

  counters.forEach((counter) => counterObserver.observe(counter));
}

const sectionLinks = document.querySelectorAll(".site-nav a[data-section]");
const sections = Array.from(sectionLinks)
  .map((link) => document.getElementById(link.dataset.section))
  .filter((section) => section instanceof HTMLElement)
  .sort((first, second) => first.offsetTop - second.offsetTop);

if (sections.length > 0) {
  const updateActiveSection = () => {
    const activationLine = window.innerHeight * 0.38;
    const passedSections = sections.filter(
      (section) => section.getBoundingClientRect().top <= activationLine,
    );
    const activeSection = passedSections[passedSections.length - 1] || sections[0];

    sectionLinks.forEach((link) => {
      if (link.dataset.section === activeSection.id) {
        link.setAttribute("aria-current", "location");
      } else {
        link.removeAttribute("aria-current");
      }
    });
  };

  let activeSectionFrame = 0;
  window.addEventListener("scroll", () => {
    if (activeSectionFrame) return;
    activeSectionFrame = window.requestAnimationFrame(() => {
      updateActiveSection();
      activeSectionFrame = 0;
    });
  }, { passive: true });
  window.addEventListener("resize", updateActiveSection);
  updateActiveSection();
}

const parallaxProfile = document.querySelector("[data-parallax]");
if (parallaxProfile instanceof HTMLElement && !prefersReducedMotion) {
  let parallaxFrame = 0;
  window.addEventListener("scroll", () => {
    if (parallaxFrame) return;
    parallaxFrame = window.requestAnimationFrame(() => {
      const offset = Math.min(window.scrollY * 0.045, 22);
      parallaxProfile.style.setProperty("--profile-parallax", `${offset}px`);
      parallaxFrame = 0;
    });
  }, { passive: true });
}

const heroSection = document.querySelector(".hero#home");
if (heroSection instanceof HTMLElement) {
  const hash = window.location.hash;
  const shouldPlayIntro = !hash || hash === "#home";
  if (shouldPlayIntro) {
    document.documentElement.classList.add("hero-intro-pending");
    heroSection.classList.add("is-intro-stage");

    let revealed = false;
    const revealHero = () => {
      if (revealed) return;
      revealed = true;
      document.documentElement.classList.remove("hero-intro-pending");
      heroSection.classList.remove("is-intro-stage");
      heroSection.classList.add("is-revealed");
    };

    window.setTimeout(revealHero, 10000);
  } else {
    document.documentElement.classList.remove("hero-intro-pending");
  }
} else {
  document.documentElement.classList.remove("hero-intro-pending");
}

if (!prefersReducedMotion) {
  const progressBar = document.createElement("div");
  progressBar.className = "scroll-progress";
  progressBar.setAttribute("aria-hidden", "true");
  document.body.prepend(progressBar);

  let progressFrame = 0;
  const updateScrollProgress = () => {
    const scrollable = document.documentElement.scrollHeight - window.innerHeight;
    const ratio = scrollable > 0 ? Math.min(Math.max(window.scrollY / scrollable, 0), 1) : 0;
    progressBar.style.transform = `scaleX(${ratio})`;
  };

  window.addEventListener("scroll", () => {
    if (progressFrame) return;
    progressFrame = window.requestAnimationFrame(() => {
      updateScrollProgress();
      progressFrame = 0;
    });
  }, { passive: true });
  window.addEventListener("resize", updateScrollProgress);
  updateScrollProgress();

  if (window.matchMedia("(hover: hover) and (pointer: fine)").matches) {
    document.querySelectorAll(".project-card, .skill-group").forEach((card) => {
      card.addEventListener("pointermove", (event) => {
        const rect = card.getBoundingClientRect();
        card.style.setProperty("--glow-x", `${event.clientX - rect.left}px`);
        card.style.setProperty("--glow-y", `${event.clientY - rect.top}px`);
      });
    });
  }
}

const typedRoleEl = document.querySelector(".typed-role[data-roles]");
if (typedRoleEl instanceof HTMLElement) {
  let roles = [];
  try {
    roles = JSON.parse(typedRoleEl.dataset.roles || "[]");
  } catch {
    roles = [];
  }

  if (roles.length > 0) {
    if (prefersReducedMotion) {
      typedRoleEl.textContent = roles.length > 1
        ? `${roles.slice(0, -1).join(", ")} & ${roles[roles.length - 1]}`
        : roles[0];
    } else {
      let roleIndex = 0;
      let charIndex = roles[0].length;
      let isDeleting = false;

      const tick = () => {
        const currentRole = roles[roleIndex];
        if (!isDeleting) {
          charIndex += 1;
          typedRoleEl.textContent = currentRole.slice(0, charIndex);
          if (charIndex >= currentRole.length) {
            isDeleting = true;
            window.setTimeout(tick, 1700);
            return;
          }
          window.setTimeout(tick, 72);
        } else {
          charIndex -= 1;
          typedRoleEl.textContent = currentRole.slice(0, charIndex);
          if (charIndex <= 0) {
            isDeleting = false;
            roleIndex = (roleIndex + 1) % roles.length;
            window.setTimeout(tick, 320);
            return;
          }
          window.setTimeout(tick, 38);
        }
      };

      window.setTimeout(() => {
        isDeleting = true;
        tick();
      }, 1700);
    }
  }
}

const contactForm = document.querySelector("#contact-form");
const formStatus = document.querySelector("#form-status");

if (contactForm instanceof HTMLFormElement && formStatus instanceof HTMLElement) {
  contactForm.addEventListener("submit", async (event) => {
    event.preventDefault();
    const ajaxAction = contactForm.dataset.ajaxAction;
    const whatsappBase = contactForm.dataset.whatsappUrl || "";
    const nameInput = contactForm.querySelector("#client-name");
    const contactInput = contactForm.querySelector("#client-contact");
    const messageInput = contactForm.querySelector("#client-message");

    const name = nameInput instanceof HTMLInputElement ? nameInput.value.trim() : "";
    const contactValue = contactInput instanceof HTMLInputElement ? contactInput.value.trim() : "";
    const message = messageInput instanceof HTMLTextAreaElement ? messageInput.value.trim() : "";

    const isEmail = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(contactValue);
    const digitsOnly = contactValue.replace(/\D/g, "");
    const isPhone = !contactValue.includes("@") && /^[+\d\s()-]+$/.test(contactValue) && digitsOnly.length >= 7;

    if (isPhone && whatsappBase) {
      const lines = [
        "Hi Soban, I reached out from your portfolio.",
        name ? `Name: ${name}` : "",
        `WhatsApp/Phone: ${contactValue}`,
        message ? `Message: ${message}` : "",
      ].filter(Boolean);
      const waUrl = `${whatsappBase}?text=${encodeURIComponent(lines.join("\n"))}`;
      window.open(waUrl, "_blank", "noopener,noreferrer");
      formStatus.className = "form-status is-success";
      formStatus.textContent = "Opening WhatsApp chat with your message...";
      contactForm.reset();
      return;
    }

    if (!isEmail) {
      formStatus.className = "form-status is-error";
      formStatus.textContent = "Please enter a valid email address or WhatsApp phone number.";
      return;
    }

    if (!ajaxAction) {
      contactForm.submit();
      return;
    }

    const submitBtn = contactForm.querySelector(".contact-submit");
    const submitLabel = contactForm.querySelector(".submit-label");
    if (submitBtn instanceof HTMLButtonElement) submitBtn.disabled = true;
    if (submitLabel instanceof HTMLElement) submitLabel.textContent = "Sending...";
    formStatus.className = "form-status";
    formStatus.textContent = "Sending your message to Soban’s Gmail...";

    try {
      const response = await fetch(ajaxAction, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Accept: "application/json",
        },
        body: JSON.stringify({
          name,
          email: contactValue,
          message: message || "(No message provided)",
          _subject: "New portfolio inquiry for Soban Khan",
          _template: "table",
          _captcha: "false",
        }),
      });
      const result = await response.json().catch(() => ({}));
      if (response.ok && result.success !== "false" && result.success !== false) {
        formStatus.className = "form-status is-success";
        formStatus.textContent = "Message sent! Soban will reply to your email soon.";
        contactForm.reset();
      } else {
        throw new Error(result.message || "Could not send message.");
      }
    } catch (err) {
      const reason = err instanceof Error && err.message ? err.message : "";
      const recipient = ajaxAction.split("/").pop() || "";
      const mailSubject = encodeURIComponent(`Portfolio Inquiry from ${name || "Client"}`);
      const mailBody = encodeURIComponent(
        `Name: ${name}\nEmail: ${contactValue}\n\n${message || "Hi Soban, I would like to connect regarding a project."}`
      );
      const gmailUrl = `https://mail.google.com/mail/?view=cm&fs=1&to=${encodeURIComponent(recipient)}&su=${mailSubject}&body=${mailBody}`;

      formStatus.className = "form-status is-error";
      formStatus.innerHTML = "";
      const msgText = document.createTextNode(
        reason
          ? `${reason} `
          : "Could not send automatically (FormSubmit needs one-time activation or live hosting). "
      );
      const fallbackLink = document.createElement("a");
      fallbackLink.href = gmailUrl;
      fallbackLink.target = "_blank";
      fallbackLink.rel = "noopener noreferrer";
      fallbackLink.textContent = "Send via Gmail ↗";
      fallbackLink.style.color = "var(--accent)";
      fallbackLink.style.textDecoration = "underline";
      formStatus.append(msgText, fallbackLink);
    } finally {
      if (submitBtn instanceof HTMLButtonElement) submitBtn.disabled = false;
      if (submitLabel instanceof HTMLElement) submitLabel.textContent = "Send message";
    }
  });
}
