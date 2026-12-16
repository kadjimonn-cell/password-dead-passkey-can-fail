# The Password Is Dead, the Passkey Can Still Fail: AI Phishing, Fake Login Pages, and Why Verification Must Beat Convenience

**Adjimon Kouatonou, MBA**, Mercy University, San Antonio  
ORCID: [0009-0005-5500-4919](https://orcid.org/0009-0005-5500-4919)  
Research Paper 14, Preprint, December 14, 2026, CC BY 4.0

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25218545.svg)](https://doi.org/10.5281/zenodo.25218545)

**DOI:** [10.5281/zenodo.25218545](https://doi.org/10.5281/zenodo.25218545)  
**Google Colab:** [Run the experiment](https://colab.research.google.com/drive/1cPqLL9NewETLCztIYaKj2P--qIqR9TTu)  
**Author hub:** [kadjimonn-cell.github.io](https://kadjimonn-cell.github.io/)

## Abstract

Passkeys remove the reusable password, but they do not remove the fake login page, the convincing AI-written lure, or the human decision made under pressure. This paper examines how AI phishing and fake login pages can still defeat the protection around a passkey, and why verification must beat convenience.

The experiment uses **88,647 URLs** (**30,647 phishing** and **58,000 legitimate**) with 111 features from the [Phishing Dataset](https://github.com/GregaVrbancic/Phishing-Dataset). A logistic-regression model reached **93.20%** clean accuracy and caught **7,024 of 7,662** phishing pages in the held-out test set. When phishing pages were disguised with trusted-looking signals (a TLS/SSL certificate, SPF, and Google indexing), the same model still caught **6,811 of 7,662**. A Gaussian Naive Bayes baseline caught **4,762**  of 7,662 phishing pages on the clean test set.

## Results

| Model | Accuracy | Phishing caught | Phishing in test set |
|---|---:|---:|---:|
| Logistic regression (clean) | 93.20% | 7,024 | 7,662 |
| Logistic regression (disguised phishing) | 92.24% | 6,811 | 7,662 |
| Gaussian Naive Bayes (clean) | 84.15% | 4,762 | 7,662 |
 |Gaussian Naive Bayes (disguised phishing) | 84.14% | 4,760 | 7,662  |

## Reproduce it

- **Google Colab:** [The_Password_Is_Dead_Passkey_Can_Still_Fail.ipynb](https://colab.research.google.com/drive/1cPqLL9NewETLCztIYaKj2P--qIqR9TTu), open it and choose **Run all**.
- **Script:** `experiment.py` in this repository.
- **Method:** 75/25 train/test split (`test_size=0.25`, `random_state=42`, stratified); `StandardScaler` + `LogisticRegression(max_iter=1000)` pipeline; `GaussianNB()` baseline. The disguise test sets `tls_ssl_certificate`, `domain_spf`, `url_google_index`, and `domain_google_index` to 1 on phishing test rows.
- **Dataset:** https://raw.githubusercontent.com/GregaVrbancic/Phishing-Dataset/master/dataset_full.csv

## Keywords

Passkey · Phishing · AI Fraud · Identity Verification · Cybersecurity · Data Protection

## Citation

Kouatonou, A. (2026). *The Password Is Dead, the Passkey Can Still Fail: AI Phishing, Fake Login Pages, and Why Verification Must Beat Convenience* (Research Paper 14) [Preprint]. Zenodo. https://doi.org/10.5281/zenodo.25218545

## License

Creative Commons Attribution 4.0 International (CC BY 4.0).


## Paper 14 links

- **LinkedIn article:** https://www.linkedin.com/pulse/password-dead-passkey-can-still-fail-research-paper-14-kouatonou--umrjc/
- **LinkedIn newsletter:** https://www.linkedin.com/pulse/research-paper-14-password-dead-passkey-can-still-fail-kouatonou--eallc/
- **Medium:** https://medium.com/@adjimonkouatonou/the-password-is-dead-the-passkey-can-still-fail-research-paper-14-4306e6de5a3e
- **Academia.edu:** https://www.academia.edu/184046785/The_Password_Is_Dead_the_Passkey_Can_Still_Fail_AI_Phishing_Fake_Login_Pages_and_Why_Verification_Must_Beat_Convenience
